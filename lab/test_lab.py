import unittest

import numpy as np
from PIL import Image

from assist import Assist, Box, Dwell, Policy
from detectors import Model, Palette, blobs, evidence
from sprites import board, fixture_model


class Vision(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bytes = fixture_model()
        cls.model = Model(cls.bytes)

    def test_both_sources_have_different_false_matches(self):
        frame = board()
        colors, models = blobs(frame, Palette()), self.model.detect(frame)
        plus = Box(65, 49, 71, 55)
        self.assertCountEqual(colors, [plus, Box(97, 89, 103, 95)])
        self.assertCountEqual(models, [plus, Box(33, 89, 39, 95)])
        self.assertEqual(evidence("agreement", colors, models, 0.3), [plus])
        self.assertEqual(evidence("color", colors, models, 0.3), colors)
        self.assertEqual(evidence("model", colors, models, 0.3), models)

    def test_actual_onnx_inference_is_image_dependent(self):
        blank = Image.new("RGB", (128, 128))
        self.assertEqual(self.model.detect(blank), [])
        blank.paste(board().crop((64, 48, 72, 56)), (8, 8))
        self.assertEqual(self.model.detect(blank), [Box(9, 9, 15, 15)])

    def test_letterbox_maps_back_to_unpadded_frame(self):
        crop = board().crop((0, 32, 128, 96))
        self.assertIn(Box(65, 17, 71, 23), self.model.detect(crop))

    def test_wrong_output_contract_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "raw detect output"):
            Model(self.bytes, classes=2)

    def test_hue_wrap_and_area(self):
        img = np.zeros((12, 12, 3), dtype=np.uint8)
        img[1:4, 3:7] = (255, 0, 6)
        img[9, 9] = (255, 2, 0)
        cfg = Palette(hue_deg=1, tolerance_deg=6, min_pixels=4)
        self.assertEqual(blobs(Image.fromarray(img), cfg), [Box(3, 1, 7, 4)])
        self.assertEqual(blobs(Image.fromarray(img), Palette()), [])


class Control(unittest.TestCase):
    box = Box(8, 8, 12, 12)

    def test_stop_swept_entry_hold_and_escape(self):
        a = Assist(Policy(release_px=5))
        p = a.step("stop", (0, 10), (20, 0), [self.box])
        self.assertEqual(p, (8, 10))
        self.assertEqual(a.step("stop", p, (3, 0), [self.box]), p)
        self.assertEqual(a.step("stop", p, (2, 0), [self.box]), (10, 10))
        self.assertEqual(a.step("stop", (10, 10), (3, 0), [self.box]), (13, 10))

    def test_stop_does_not_hold_a_missing_or_departed_part(self):
        a = Assist()
        p = a.step("stop", (4, 10), (6, 0), [self.box])
        self.assertEqual(a.step("stop", p, (2, 0), []), (10, 10))
        self.assertEqual(a.step("stop", (10, 10), (2, 0), [Box(22, 8, 26, 12)]), (12, 10))

    def test_off_and_slow(self):
        a = Assist()
        self.assertEqual(a.step("off", (9, 9), (3, 2), [self.box]), (12, 11))
        self.assertEqual(a.step("slow", (200, 200), (4, 0), [self.box]), (204, 200))
        self.assertTrue(9 < a.step("slow", (9, 10), (2, 0), [self.box])[0] < 11)
        self.assertEqual(a.step("slow", (9, 10), (0, 0), [self.box]), (9, 10))

    def test_snap_is_bounded_and_requires_manual_approach(self):
        a = Assist(Policy(snap_cap=1.5))
        self.assertEqual(a.step("snap", (4, 10), (2, 0), [self.box]), (7.5, 10))
        self.assertEqual(a.step("snap", (8, 10), (1.7, 0), [self.box]), (9.7, 10))
        self.assertEqual(a.step("snap", (8, 10), (-1, 0), [self.box]), (7, 10))
        self.assertEqual(a.step("snap", (8, 10), (0, 0), [self.box]), (8, 10))

    def test_trigger_inner_zone_dwell_rearm_and_stale_gap(self):
        d = Dwell(Policy(dwell_ms=30, max_gap_ms=50, trigger_fraction=.5))
        points = [(0, 8), (10, 10), (40, 10), (45, 10), (46, 8), (47, 10), (110, 10), (140, 10)]
        self.assertEqual([d.observe(t, (x, 10), [self.box]) for t, x in points],
                         [False, False, True, False, False, False, False, True])
        self.assertFalse(d.observe(141, (10, 10), []))
        with self.assertRaisesRegex(ValueError, "increase"):
            d.observe(140, (10, 10), [self.box])

    def test_different_part_starts_a_new_dwell(self):
        d = Dwell(Policy(dwell_ms=30))
        self.assertFalse(d.observe(0, (10, 10), [self.box]))
        self.assertFalse(d.observe(30, (50, 50), [Box(48, 48, 52, 52)]))


if __name__ == "__main__":
    unittest.main()
