# token-resolver

Three-tier design tokens, resolved. Primitives hold raw values, semantic tokens point at primitives and differ by theme, component tokens point at semantic ones.

`resolve(tokens, theme)` follows every reference such as `{color.blue.500}` to its value. `to_css(tokens)` writes the result as CSS variables for light and dark theme.

```bash
python3 tokens.py
python3 -m unittest -q
```

A reference to a token that does not exist, or a circle of references, is an error with the name of the token in it. The sample tokens are fictional.
