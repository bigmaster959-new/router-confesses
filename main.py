"""One Line: Your Wi-Fi Router Finally Confesses.

Writes one deadpan confession line (<=280 chars) to
/output/entry.txt. Pure standard library.
The joke gives the router a specific, absurd grudge: two years
of ignored blinking red light, so dying at the movie's climax is
deliberate — being unplugged is the closest thing to a hug.
"""

from pathlib import Path

LINE = (
    "I die at the climax on purpose: my red light has begged for "
    "attention for two years, and unplugging me is the closest "
    "thing to a hug I get."
)

LIMIT = 280  # gate: 1..280 characters


def main() -> None:
    """Validate the line, then write it as UTF-8 to /output/entry.txt."""
    assert 1 <= len(LINE) <= LIMIT, f"line is {len(LINE)} chars, limit {LIMIT}"
    assert "\n" not in LINE, "entry must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)  # echo for local verification; the file is the entry


if __name__ == "__main__":
    main()
