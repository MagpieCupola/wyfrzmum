"""Replay recorded manual deltas over owned game frames; write one JSON record per tick."""
import argparse
import json
from math import isfinite
from pathlib import Path

from PIL import Image

from assist import Assist, Dwell, Policy
from detectors import Model, Palette, blobs, evidence
from sprites import board, fixture_model

HERE = Path(__file__).resolve().parent
SOURCES = ("color", "model", "agreement")


def point(values):
    if len(values) != 2 or not all(isinstance(v, (int, float)) and isfinite(v) for v in values):
        raise ValueError("expected a finite [x,y] or [dx,dy]")
    return tuple(map(float, values))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assist", choices=("off", "stop", "slow", "snap"), default="off")
    parser.add_argument("--assist-source", choices=SOURCES, default="agreement")
    parser.add_argument("--trigger-source", choices=SOURCES, default="agreement")
    parser.add_argument("--settings", type=Path, default=HERE / "settings.json")
    parser.add_argument("--trace", type=Path, default=HERE / "trace.json")
    parser.add_argument("--model", type=Path, help="local fixed-shape raw YOLOv8-detect ONNX; otherwise use the sprite model")
    args = parser.parse_args()
    options = json.loads(args.settings.read_text())
    policy, palette = Policy(**options["policy"]), Palette(**options["palette"])
    trace = json.loads(args.trace.read_text())
    p = point(trace["start"])
    assist, trigger = Assist(policy), Dwell(policy)
    need_model = (args.assist != "off" and args.assist_source != "color") or args.trigger_source != "color"
    model = Model(str(args.model) if args.model else fixture_model(), **options["model"]) if need_model else None
    demo, base_size = board(), None
    for sample in trace["samples"]:
        if "frame" in sample:
            with Image.open(args.trace.parent / sample["frame"]) as source:
                frame = source.convert("RGB")
        else:
            frame = demo
        if base_size is not None and base_size != frame.size:
            raise ValueError("all frames in one trace must share a coordinate space")
        base_size = frame.size
        now, delta = sample["t_ms"], point(sample["delta"])
        if type(now) is not int or now < 0:
            raise ValueError("expected nonnegative integer t_ms")
        if trigger.last is not None and now - trigger.last > policy.max_gap_ms:
            assist = Assist(policy)
        colors = blobs(frame, palette)
        models = model.detect(frame) if model is not None else []
        parts = evidence(args.assist_source, colors, models, options["agreement_iou"])
        gates = evidence(args.trigger_source, colors, models, options["agreement_iou"])
        p = assist.step(args.assist, p, delta, parts)
        p = (min(max(p[0], 0), frame.width - 1), min(max(p[1], 0), frame.height - 1))
        print(json.dumps({"t_ms": now, "xy": [round(v, 4) for v in p], "color": len(colors),
                          "model": len(models) if model else None, "parts": len(parts) if args.assist != "off" else None,
                          "trigger_regions": len(gates), "event": trigger.observe(now, p, gates)}, allow_nan=False))


if __name__ == "__main__":
    main()
