"""Writes the README's card, once per theme.

Run from the repository root:

    nix-shell --run 'python3 scripts/build.py'
"""

from pathlib import Path

import fonts
from card import render
from content import THEMES, all_text

OUT_DIR = Path(__file__).resolve().parent.parent / "assets"


def main() -> None:
    regular_text, bold_text = all_text()
    regular = fonts.load(400, regular_text)
    bold = fonts.load(700, bold_text)

    OUT_DIR.mkdir(exist_ok=True)
    for theme in THEMES:
        path = OUT_DIR / f"card-{theme.name}.svg"
        path.write_text(render(theme, regular, bold))
        print(f"wrote {path.relative_to(OUT_DIR.parent)} ({path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
