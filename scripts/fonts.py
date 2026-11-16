"""Geist Mono faces, subset to the card's characters and inlined as data URIs.

GitHub shows the card through <img>, where an SVG may not load anything
external, so the fonts have to travel inside it.
"""

import base64
import io
from dataclasses import dataclass
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

FONT_DIR = Path(__file__).resolve().parent.parent / "fonts"


@dataclass
class Face:
    weight: int
    units_per_em: int
    ascent: int
    descent: int
    advance: int
    data_uri: str

    def width(self, text: str, size: float) -> float:
        """Every glyph in a monospace face shares one advance."""
        return len(text) * self.advance * size / self.units_per_em

    def baseline(self, top: float, line_height: float, size: float) -> float:
        """Where CSS would put the baseline of a line box starting at top."""
        scale = size / self.units_per_em
        content = (self.ascent + self.descent) * scale
        return top + (line_height - content) / 2 + self.ascent * scale


def load(weight: int, text: str) -> Face:
    font = TTFont(FONT_DIR / f"geist-mono-{weight}.woff2")
    glyph = font.getBestCmap()[ord("0")]
    return Face(
        weight=weight,
        units_per_em=font["head"].unitsPerEm,
        ascent=font["hhea"].ascent,
        descent=-font["hhea"].descent,
        advance=font["hmtx"][glyph][0],
        data_uri=_subset(font, text),
    )


def _subset(font: TTFont, text: str) -> str:
    options = subset.Options()
    options.flavor = "woff2"
    # No ligatures or alternates, so "--verbose" keeps its two hyphens.
    options.layout_features = []
    subsetter = subset.Subsetter(options)
    subsetter.populate(text=text)
    subsetter.subset(font)
    font.flavor = "woff2"

    buffer = io.BytesIO()
    font.save(buffer)
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:font/woff2;base64,{encoded}"


def font_face_css(face: Face) -> str:
    return (
        '@font-face{font-family:"Geist Mono";'
        f"font-weight:{face.weight};"
        f'src:url({face.data_uri}) format("woff2")}}'
    )
