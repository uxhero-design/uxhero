"""Resolve three-tier design tokens for light and dark theme.

A teaching example. Standard library only.

A token set is a dict:
    {"primitive": {name: value},
     "semantic":  {name: {"light": ref_or_value, "dark": ref_or_value}},
     "component": {name: ref_or_value}}
A reference is written as "{token.name}".
"""
import re

REFERENCE = re.compile(r"^\{([^{}]+)\}$")
THEMES = ("light", "dark")


class TokenError(ValueError):
    pass


def _flat(tokens: dict, theme: str) -> dict[str, str]:
    if theme not in THEMES:
        raise TokenError(f"unknown theme: {theme}")
    flat = dict(tokens.get("primitive", {}))
    for name, by_theme in tokens.get("semantic", {}).items():
        if theme not in by_theme:
            raise TokenError(f"{name} has no value for the {theme} theme")
        flat[name] = by_theme[theme]
    flat.update(tokens.get("component", {}))
    return flat


def resolve(tokens: dict, theme: str = "light") -> dict[str, str]:
    """Every token of the set with its final value for the theme."""
    flat = _flat(tokens, theme)

    def value_of(name: str, seen: tuple[str, ...]) -> str:
        if name in seen:
            raise TokenError("circular reference: " + " -> ".join(seen + (name,)))
        if name not in flat:
            raise TokenError(f"unknown token: {name}")
        match = REFERENCE.match(str(flat[name]))
        return value_of(match.group(1), seen + (name,)) if match else flat[name]

    return {name: value_of(name, ()) for name in flat}


def css_name(token: str) -> str:
    return "--" + token.replace(".", "-")


def to_css(tokens: dict) -> str:
    """CSS variables: light theme on :root, dark theme on [data-theme="dark"] (only what differs)."""
    light, dark = resolve(tokens, "light"), resolve(tokens, "dark")
    lines = [":root {"]
    lines += [f"  {css_name(name)}: {light[name]};" for name in sorted(light)]
    lines += ["}", '[data-theme="dark"] {']
    lines += [f"  {css_name(name)}: {dark[name]};" for name in sorted(dark) if dark[name] != light[name]]
    lines.append("}")
    return "\n".join(lines)


if __name__ == "__main__":
    # Fictional tokens.
    SAMPLE = {
        "primitive": {"color.blue.500": "#3b82f6", "color.gray.900": "#111827", "color.white": "#ffffff"},
        "semantic": {
            "color.surface": {"light": "{color.white}", "dark": "{color.gray.900}"},
            "color.text": {"light": "{color.gray.900}", "dark": "{color.white}"},
            "color.accent": {"light": "{color.blue.500}", "dark": "{color.blue.500}"},
        },
        "component": {"button.background": "{color.accent}", "button.label": "{color.white}"},
    }
    print(to_css(SAMPLE))
