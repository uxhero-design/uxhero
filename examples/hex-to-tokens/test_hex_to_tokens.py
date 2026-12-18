import unittest

from hex_to_tokens import distance, find_hardcoded, nearest_token, normalise, share_on_tokens

TOKENS = {"brand": "#3b82f6", "text": "#111827", "surface": "#ffffff"}


class HexToTokens(unittest.TestCase):
    def test_normalise_short_and_upper(self):
        self.assertEqual(normalise("#ABC"), "#aabbcc")
        self.assertEqual(normalise("#3B82F6"), "#3b82f6")

    def test_normalise_rejects_bad_value(self):
        with self.assertRaises(ValueError):
            normalise("#12")

    def test_distance_same_colour_is_zero(self):
        self.assertEqual(distance("#fff", "#ffffff"), 0)

    def test_nearest_token(self):
        self.assertEqual(nearest_token("#3b82f6", TOKENS), ("brand", 0.0))
        self.assertEqual(nearest_token("#121828", TOKENS)[0], "text")

    def test_nearest_token_needs_tokens(self):
        with self.assertRaises(ValueError):
            nearest_token("#000000", {})

    def test_find_hardcoded_verdicts(self):
        css = ".a { color: #3B82F6; }\n.b { color: #121828; }\n.c { color: #f59e0b; }"
        found = find_hardcoded(css, TOKENS)
        self.assertEqual([item["verdict"] for item in found], ["exact", "close", "new"])
        self.assertEqual([item["line"] for item in found], [1, 2, 3])

    def test_ignores_text_without_colours(self):
        self.assertEqual(find_hardcoded("margin: 0 auto; /* issue #42 */", TOKENS), [])

    def test_share_on_tokens(self):
        found = find_hardcoded("#fff #3b82f6 #f59e0b #123456", TOKENS)
        self.assertEqual(share_on_tokens(found), 0.5)
        self.assertEqual(share_on_tokens([]), 1.0)


if __name__ == "__main__":
    unittest.main()
