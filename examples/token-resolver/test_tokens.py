import unittest

from tokens import TokenError, css_name, resolve, to_css

SAMPLE = {
    "primitive": {"color.blue.500": "#3b82f6", "color.gray.900": "#111827", "color.white": "#ffffff"},
    "semantic": {
        "color.surface": {"light": "{color.white}", "dark": "{color.gray.900}"},
        "color.accent": {"light": "{color.blue.500}", "dark": "{color.blue.500}"},
    },
    "component": {"button.background": "{color.accent}"},
}


class Tokens(unittest.TestCase):
    def test_resolves_through_three_tiers(self):
        self.assertEqual(resolve(SAMPLE, "light")["button.background"], "#3b82f6")

    def test_theme_changes_semantic_value(self):
        self.assertEqual(resolve(SAMPLE, "light")["color.surface"], "#ffffff")
        self.assertEqual(resolve(SAMPLE, "dark")["color.surface"], "#111827")

    def test_unknown_token(self):
        broken = {"primitive": {}, "component": {"a": "{missing}"}}
        with self.assertRaisesRegex(TokenError, "unknown token: missing"):
            resolve(broken)

    def test_circular_reference(self):
        broken = {"component": {"a": "{b}", "b": "{a}"}}
        with self.assertRaisesRegex(TokenError, "circular reference"):
            resolve(broken)

    def test_missing_theme_value(self):
        broken = {"semantic": {"color.text": {"light": "#000000"}}}
        with self.assertRaisesRegex(TokenError, "dark"):
            resolve(broken, "dark")

    def test_unknown_theme(self):
        with self.assertRaises(TokenError):
            resolve(SAMPLE, "sepia")

    def test_css(self):
        css = to_css(SAMPLE)
        self.assertEqual(css_name("button.background"), "--button-background")
        self.assertIn("  --button-background: #3b82f6;", css)
        dark = css.split('[data-theme="dark"] {')[1]
        self.assertIn("--color-surface: #111827;", dark)
        self.assertNotIn("--color-accent", dark)


if __name__ == "__main__":
    unittest.main()
