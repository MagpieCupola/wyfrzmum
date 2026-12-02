"""Detection on a supplied RGB game frame. Boxes are in original frame pixels."""
from collections import deque
from dataclasses import dataclass

import numpy as np
from PIL import Image

from assist import Box


@dataclass(frozen=True)
class Palette:
    hue_deg: float = 300
    tolerance_deg: float = 12
    min_sat: float = 0.55
    min_value: float = 0.45
    min_pixels: int = 8
    max_pixels: int = 256

    def __post_init__(self):
        if not (0 <= self.hue_deg < 360 and 0 <= self.tolerance_deg <= 180
                and 0 <= self.min_sat <= 1 and 0 <= self.min_value <= 1
                and 0 < self.min_pixels <= self.max_pixels):
            raise ValueError("invalid palette")


def blobs(image: Image.Image, palette: Palette) -> list[Box]:
    hsv = np.asarray(image.convert("RGB").convert("HSV"), dtype=np.float32)
    hue = hsv[:, :, 0] * (360.0 / 255)
    mask = (np.abs((hue - palette.hue_deg + 180) % 360 - 180) <= palette.tolerance_deg)
    mask &= (hsv[:, :, 1] >= palette.min_sat * 255) & (hsv[:, :, 2] >= palette.min_value * 255)
    height, width = mask.shape
    boxes = []
    for y, x in zip(*np.nonzero(mask)):
        if not mask[y, x]:
            continue
        q = deque([(y, x)])
        mask[y, x] = False
        x0 = x1 = x
        y0 = y1 = y
        area = 0
        while q:
            cy, cx = q.popleft()
            area += 1
            x0, x1 = min(x0, cx), max(x1, cx)
            y0, y1 = min(y0, cy), max(y1, cy)
            for yy in range(max(0, cy - 1), min(height, cy + 2)):
                for xx in range(max(0, cx - 1), min(width, cx + 2)):
                    if mask[yy, xx]:
                        mask[yy, xx] = False
                        q.append((yy, xx))
        if palette.min_pixels <= area <= palette.max_pixels:
            boxes.append(Box(int(x0), int(y0), int(x1) + 1, int(y1) + 1))
    return boxes


class Model:
    """Raw YOLOv8 detect contract; single input/output, fixed shape, no built-in NMS."""
    def __init__(self, path_or_bytes, classes=1, part_class=0, confidence=0.65, nms_iou=0.45):
        import onnxruntime as ort

        if not (0 <= part_class < classes and 0 < confidence <= 1 and 0 < nms_iou <= 1):
            raise ValueError("invalid model class or threshold")
        options = ort.SessionOptions()
        options.intra_op_num_threads = 1
        self.session = ort.InferenceSession(path_or_bytes, sess_options=options, providers=["CPUExecutionProvider"])
        inputs, outputs = self.session.get_inputs(), self.session.get_outputs()
        if len(inputs) != 1 or len(outputs) != 1:
            raise ValueError("expected exactly one image input and one raw detect output")
        inp, out = inputs[0], outputs[0]
        if (inp.type != "tensor(float)" or len(inp.shape) != 4 or inp.shape[:2] != [1, 3]
                or not all(isinstance(v, int) and v > 0 for v in inp.shape[2:])):
            raise ValueError("expected fixed float32 [1,3,H,W] RGB input")
        if (out.type != "tensor(float)" or len(out.shape) != 3 or out.shape[1] != 4 + classes):
            raise ValueError("expected float32 [1,4+class_count,N] raw detect output")
        self.input_name, self.output_name = inp.name, out.name
        self.h, self.w = inp.shape[2:]
        self.part_class, self.confidence, self.nms_iou = part_class, confidence, nms_iou
        self.classes = classes

    def detect(self, image: Image.Image) -> list[Box]:
        w, h = image.size
        scale = min(self.w / w, self.h / h)
        rw, rh = max(1, round(w * scale)), max(1, round(h * scale))
        x, y = (self.w - rw) // 2, (self.h - rh) // 2
        canvas = Image.new("RGB", (self.w, self.h), (114, 114, 114))
        canvas.paste(image.convert("RGB").resize((rw, rh), Image.Resampling.BILINEAR), (x, y))
        feed = np.ascontiguousarray(np.asarray(canvas).transpose(2, 0, 1)[None], dtype=np.float32) / 255
        raw, = self.session.run([self.output_name], {self.input_name: feed})
        if raw.ndim != 3 or raw.shape[:2] != (1, 4 + self.classes):
            raise ValueError("unexpected runtime output layout")
        rows = raw[0].T
        scores = rows[:, 4:]
        keep = (scores.argmax(1) == self.part_class) & (scores[:, self.part_class] >= self.confidence)
        keep &= np.isfinite(rows).all(1) & ((scores >= 0) & (scores <= 1)).all(1)
        candidates = []
        for row in rows[keep]:
            cx, cy, bw, bh = map(float, row[:4])
            b = Box(max(0, (cx - bw / 2 - x) * w / rw), max(0, (cy - bh / 2 - y) * h / rh),
                    min(w, (cx + bw / 2 - x) * w / rw), min(h, (cy + bh / 2 - y) * h / rh))
            if b.right > b.left and b.bottom > b.top:
                candidates.append((float(row[4 + self.part_class]), b))
        retained = []
        for _, b in sorted(candidates, key=lambda pair: -pair[0]):
            if all(b.iou(other) < self.nms_iou for other in retained):
                retained.append(b)
        return retained


def evidence(source: str, colors: list[Box], models: list[Box], overlap: float) -> list[Box]:
    if not 0 < overlap <= 1:
        raise ValueError("agreement IoU must be in (0,1]")
    if source == "color":
        return colors
    if source == "model":
        return models
    if source == "agreement":
        return [m for m in models if any(m.iou(c) >= overlap for c in colors)]
    raise ValueError("choose color, model, or agreement")
