"""Procedural game board and a small learned ONNX glyph detector (not YOLO weights)."""
import numpy as np
from PIL import Image

SIZE = 128
CELL = 8


def patterns():
    y, x = np.indices((CELL, CELL))
    core = (x >= 1) & (x <= 6) & (y >= 1) & (y <= 6)
    cross = core & (((x == 3) | (x == 4)) | ((y == 3) | (y == 4)))
    ring = core & ((x == 1) | (x == 6) | (y == 1) | (y == 6))
    return (cross, core, ring, x == y, core & (x == 3), core & (y == 3), np.zeros_like(core))


def board() -> Image.Image:
    pixels = np.full((SIZE, SIZE, 3), 14, dtype=np.uint8)
    cross, square, *_ = patterns()
    for x, y, rgb, mark in [(64, 48, (245, 25, 245), cross),
                            (32, 88, (24, 225, 246), cross), (96, 88, (245, 25, 245), square)]:
        pixels[y:y+CELL, x:x+CELL][mark] = rgb
        pixels[y+8:y+14, x+1:x+7] = 42
    return Image.fromarray(pixels)


def fixture_model() -> bytes:
    """Fit a logistic filter on generated positive/negative tiles, then export it."""
    import onnx
    from onnx import TensorProto as T, helper as H, numpy_helper as N

    rng = np.random.default_rng(17)
    masks = patterns()
    labels = np.array([1, 0] * 160)
    samples = []
    for pos in labels:
        mask = masks[0 if pos else rng.integers(1, len(masks))]
        tile = rng.uniform(0.02, 0.22) + mask * rng.uniform(0.32, 0.74) + rng.normal(0, 0.018, (8, 8))
        samples.append(tile.ravel())
    X = np.column_stack((samples, np.ones(len(samples))))
    weights = np.zeros(X.shape[1])
    for _ in range(360):
        prob = 1 / (1 + np.exp(-(X @ weights)))
        weights -= 0.85 * (X.T @ (prob - labels) / len(X))
    kernel = np.tile(weights[:-1].reshape(1, 1, 8, 8) / 3, (1, 3, 1, 1))
    yy, xx = np.indices((SIZE // CELL, SIZE // CELL))
    coords = np.stack((xx * 8 + 4, yy * 8 + 4, np.full_like(xx, 6), np.full_like(yy, 6))).reshape(1, 4, -1)
    initial = [N.from_array(arr.astype(dtype), name) for name, arr, dtype in (
        ("kernel", kernel, "float32"), ("bias", weights[-1:], "float32"),
        ("flat", np.array([1, 1, -1]), "int64"), ("boxes", coords, "float32"))]
    nodes = [H.make_node("Conv", ["rgb", "kernel", "bias"], ["logit"], strides=[8, 8]),
             H.make_node("Sigmoid", ["logit"], ["map"]), H.make_node("Reshape", ["map", "flat"], ["score"]),
             H.make_node("Concat", ["boxes", "score"], ["detections"], axis=1)]
    graph = H.make_graph(nodes, "procedural_badge_filter", [H.make_tensor_value_info("rgb", T.FLOAT, [1, 3, SIZE, SIZE])],
                         [H.make_tensor_value_info("detections", T.FLOAT, [1, 5, coords.shape[2]])], initial)
    model = H.make_model(graph, opset_imports=[H.make_opsetid("", 13)], ir_version=8)
    onnx.checker.check_model(model)
    return model.SerializeToString()
