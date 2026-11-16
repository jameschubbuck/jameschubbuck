"""Lays the card out as an SVG, in the home page's measurements.

Sizes are CSS pixels from the site's Tailwind classes, so the card matches the
page when GitHub shows it at its natural width.
"""

from xml.sax.saxutils import escape

from content import ICONS, SCRIPT, TITLE, Command, Output, Theme
from fonts import Face, font_face_css

WIDTH = 456  # The site's 520px column, less p-8 either side.

TITLE_SIZE = 36  # text-4xl
TITLE_LINE = 40
RULE_Y = TITLE_LINE + 20 + 0.5  # pb-5, centred on the pixel
WINDOW_Y = RULE_Y + 0.5 + 40  # mb-2 plus the column's gap-8

BAR_HEIGHT = 34  # Its top border, p-2 around a 16px icon, and its bottom border
ICON = 16
PAD = 8  # p-2
TEXT_SIZE = 14  # text-sm
LINE = 20
GAP = 4  # gap-y-1
MIN_WINDOW_HEIGHT = 200

STYLE = 'text{font-family:"Geist Mono",ui-monospace,monospace;fill:%s}.b{font-weight:700}'


def render(theme: Theme, regular: Face, bold: Face) -> str:
    body, body_height = _terminal_body(regular, bold)
    window_height = max(MIN_WINDOW_HEIGHT, BAR_HEIGHT + PAD + body_height + PAD + 1)
    height = WINDOW_Y + window_height

    style = STYLE % theme.foreground
    fonts = font_face_css(regular) + font_face_css(bold)
    return "\n".join(
        [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height:g}"'
            f' viewBox="0 0 {WIDTH} {height:g}">',
            f"<style>{fonts}{style}</style>",
            _title(regular),
            f'<path d="M0 {RULE_Y:g}H{WIDTH}" stroke="{theme.border}"/>',
            f'<g transform="translate(0 {WINDOW_Y:g})">',
            _window(theme, window_height),
            f'<g transform="translate({PAD + 1} {BAR_HEIGHT + PAD})">',
            body,
            "</g>",
            "</g>",
            "</svg>",
            "",
        ]
    )


def _title(face: Face) -> str:
    """The three words, spread across the column as justify-between would."""
    widths = [face.width(word, TITLE_SIZE) for word in TITLE]
    gap = (WIDTH - sum(widths)) / (len(TITLE) - 1)
    y = face.baseline(0, TITLE_LINE, TITLE_SIZE)
    parts, x = [], 0.0
    for word, width in zip(TITLE, widths):
        parts.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{TITLE_SIZE}">{word}</text>')
        x += width + gap
    return "\n".join(parts)


def _window(theme: Theme, height: float) -> str:
    inner = WIDTH - 1
    return "\n".join(
        [
            f'<rect x=".5" y=".5" width="{inner}" height="{height - 1:g}"'
            f' fill="{theme.window}" stroke="{theme.border}"/>',
            f'<rect x="1" y="1" width="{inner - 1}" height="{BAR_HEIGHT - 2}" fill="{theme.bar}"/>',
            f'<path d="M1 {BAR_HEIGHT - 0.5}H{inner}" stroke="{theme.border}"/>',
            _icon("x", PAD + 1, theme.muted),
            _icon(theme.toggle, WIDTH - PAD - 1 - ICON, theme.muted),
        ]
    )


def _icon(name: str, x: float, colour: str) -> str:
    y = PAD + 1
    return (
        f'<g transform="translate({x:g} {y}) scale({ICON / 24:.4f})" fill="none"'
        f' stroke="{colour}" stroke-width="2" stroke-linecap="round"'
        f' stroke-linejoin="round">{ICONS[name]}</g>'
    )


def _terminal_body(regular: Face, bold: Face) -> tuple[str, float]:
    """The script's lines, top to bottom, and the height they take up."""
    parts, top = [], 0.0
    for item in SCRIPT:
        if isinstance(item, Command):
            parts.append(_line(item.text, top, bold))
            top += LINE
        else:
            for line in item.lines:
                parts.append(_line(line, top, regular))
                top += LINE
        top += GAP
    return "\n".join(parts), top - GAP


def _line(text: str, top: float, face: Face) -> str:
    y = face.baseline(top, LINE, TEXT_SIZE)
    weight = ' class="b"' if face.weight == 700 else ""
    return f'<text{weight} x="0" y="{y:.2f}" font-size="{TEXT_SIZE}">{escape(text)}</text>'
