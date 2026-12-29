"""Run: python -m unittest discover -s tests (with any supported webcolors installed: >= 1.13, not 24.6.x or 24.7.x)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from webcolor_names import webcolor_hex_to_names  # noqa: E402


class WebcolorHexToNames(unittest.TestCase):
    def test_merges_every_naming_system(self):
        names = webcolor_hex_to_names()
        self.assertEqual(names["#ff0000"], "red")
        self.assertEqual(names["#ffa500"], "orange")  # CSS2.1 and later
        self.assertEqual(names["#6495ed"], "cornflowerblue")  # CSS3 only
        self.assertGreater(len(names), 130)

    def test_keys_are_lowercase_hex(self):
        for hex_value in webcolor_hex_to_names():
            self.assertRegex(hex_value, r"^#[0-9a-f]{6}$")


if __name__ == "__main__":
    unittest.main()
