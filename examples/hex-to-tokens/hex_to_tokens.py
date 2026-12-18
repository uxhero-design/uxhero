"""Find hardcoded hex colours and propose the nearest design token.

A teaching example. Standard library only.
"""
import re

HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


def normalise(hex_colour: str) -> str:
    """'#ABC' and '#aabbcc' both become '#aabbcc'."""
    value = hex_colour.lstrip("#").lower()
    if len(value) == 3:
        value = "".join(ch * 2 for ch in value)
    if len(value) != 6 or any(ch not in "0123456789abcdef" for ch in value):
        raise ValueError(f"not a hex colour: {hex_colour!r}")
    return "#" + value


def rgb(hex_colour: str) -> tuple[int, int, int]:
    value = normalise(hex_colour)[1:]
    return int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16)


def distance(a: str, b: str) -> float:
    """Distance between two colours in RGB. 0 is the same colour, about 441 is black to white."""
    return sum((x - y) ** 2 for x, y in zip(rgb(a), rgb(b))) ** 0.5


def nearest_token(hex_colour: str, tokens: dict[str, str]) -> tuple[str, float]:
    """The name of the token closest to the colour, and how far it is."""
    if not tokens:
        raise ValueError("no tokens given")
    name = min(tokens, key=lambda key: (distance(hex_colour, tokens[key]), key))
    return name, round(distance(hex_colour, tokens[name]), 1)


def find_hardcoded(text: str, tokens: dict[str, str], close: float = 12.0) -> list[dict]:
    """Every hex colour in the text with its line, the nearest token and a verdict.

    verdict: 'exact' (same colour as a token), 'close' (within `close`), 'new' (not in the system).
    """
    found = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        for match in HEX.finditer(line):
            colour = normalise(match.group())
            name, gap = nearest_token(colour, tokens)
            verdict = "exact" if gap == 0 else "close" if gap <= close else "new"
            found.append(
                {"line": line_number, "hex": colour, "token": name, "distance": gap, "verdict": verdict}
            )
    return found


def share_on_tokens(found: list[dict]) -> float:
    """The share of colours that already match a token exactly, from 0 to 1."""
    if not found:
        return 1.0
    return round(sum(1 for item in found if item["verdict"] == "exact") / len(found), 2)


if __name__ == "__main__":
    # Fictional tokens and CSS.
    TOKENS = {"color.brand.500": "#3b82f6", "color.text.primary": "#111827", "color.surface": "#ffffff"}
    CSS = """
    .button { background: #3B82F6; color: #fff; }
    .title  { color: #121828; }
    .badge  { background: #F59E0B; }
    """
    report = find_hardcoded(CSS, TOKENS)
    for item in report:
        print(f"line {item['line']}: {item['hex']} -> {item['token']} ({item['verdict']}, {item['distance']})")
    print("on tokens:", share_on_tokens(report))
