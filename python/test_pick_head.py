"""pick_head chooses the punctuated head of a v4 dual-head model; standard library only."""

import unittest

from gigaam_server import pick_head


class PickHeadTests(unittest.TestCase):
    def test_v3_single_head_list_is_returned_as_is(self):
        decoded = [("привет", None)]
        self.assertIs(pick_head(decoded), decoded)

    def test_v4_prefers_the_e2e_head(self):
        decoded = {"e2e": [("Привет.", None)], "raw": [("привет", None)]}
        self.assertEqual(pick_head(decoded), [("Привет.", None)])

    def test_v4_falls_back_to_raw_when_e2e_is_missing(self):
        self.assertEqual(pick_head({"raw": [("привет", None)]}), [("привет", None)])

    def test_v4_without_heads_gives_no_text(self):
        self.assertEqual(pick_head({}), [])


if __name__ == "__main__":
    unittest.main()
