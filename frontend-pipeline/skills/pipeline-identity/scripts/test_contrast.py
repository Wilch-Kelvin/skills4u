"""Unit tests for contrast.py. Run: python3 -m unittest discover -s scripts"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contrast  # noqa: E402


class RatioTests(unittest.TestCase):
    def test_black_on_white_is_21(self):
        self.assertAlmostEqual(contrast.ratio("#000000", "#FFFFFF"), 21.0, places=2)

    def test_same_colour_is_1(self):
        self.assertAlmostEqual(contrast.ratio("#7C3AED", "#7C3AED"), 1.0, places=6)

    def test_order_does_not_matter_for_opaque(self):
        self.assertAlmostEqual(contrast.ratio("#FFFFFF", "#000000"),
                               contrast.ratio("#000000", "#FFFFFF"), places=6)

    def test_short_hex_matches_long(self):
        self.assertAlmostEqual(contrast.ratio("#FFF", "#000"),
                               contrast.ratio("#FFFFFF", "#000000"), places=6)

    def test_known_grey_fails_body_passes_large(self):
        # #949494 on white is about 3.0:1, the classic "looks fine, fails AA" grey.
        r = contrast.ratio("#949494", "#FFFFFF")
        self.assertLess(r, 4.5)
        self.assertGreaterEqual(r, 2.9)

    def test_alpha_is_composited_over_background(self):
        # Fully transparent text has the background's colour, so ratio 1.
        self.assertAlmostEqual(contrast.ratio("#00000000", "#FFFFFF"), 1.0, places=6)

    def test_bad_colour_raises(self):
        with self.assertRaises(ValueError):
            contrast.parse("#12345")


class MainTests(unittest.TestCase):
    def test_exit_code_2_when_any_pair_fails_body(self):
        self.assertEqual(contrast.main(["#000000:#FFFFFF", "#949494:#FFFFFF"]), 2)

    def test_exit_code_0_when_all_pass(self):
        self.assertEqual(contrast.main(["#000000:#FFFFFF"]), 0)

    def test_no_args_prints_usage_and_returns_1(self):
        self.assertEqual(contrast.main([]), 1)


if __name__ == "__main__":
    unittest.main()
