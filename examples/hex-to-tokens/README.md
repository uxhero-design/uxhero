# hex-to-tokens

The first step of a design system audit: find every colour typed by hand and say which token it should be.

`find_hardcoded(text, tokens)` returns, for each hex colour in the text, the token with exactly that colour or the nearest one, with the distance between them.

```bash
python3 hex_to_tokens.py
python3 -m unittest -q
```

The distance is a simple one in RGB. It is enough to tell "this is the brand blue, slightly off" from "this colour is not in the system". The sample tokens and CSS are fictional.

In the courses the same idea runs inside Figma, as a script for the Code Runner plugin that binds layers to variables.
