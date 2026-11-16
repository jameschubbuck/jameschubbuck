"""What the card says and the colours it says it in.

The words follow the home page of jameschubbuck.com once its terminal has
finished typing.
"""

from dataclasses import dataclass

TITLE = ("ABOUT:", "JAMES", "CHUBBUCK")


@dataclass
class Command:
    """A bold prompt line, like the site's typing-line."""

    text: str


@dataclass
class Output:
    """Plain output lines, like the site's fade-in."""

    lines: tuple[str, ...]


SCRIPT = (
    Command("$ whoami"),
    Output(("james.chubbuck",)),
    Command("$ !$ --verbose"),
    Output(
        (
            "Aspiring engineer @ Stanford University. Reputedly",
            "competent programmer and avid open source",
            "enthusiast.",
        )
    ),
    # The card itself links to the site, so the last command says where to.
    Command("$ xdg-open https://jameschubbuck.com"),
)


@dataclass
class Theme:
    name: str
    foreground: str
    muted: str
    border: str
    bar: str
    window: str
    # The site shows whichever theme the toggle would switch to.
    toggle: str


THEMES = (
    Theme(
        name="light",
        foreground="#0a0a0a",
        muted="#737373",
        border="#d4d4d4",
        bar="#f5f5f5",
        window="#ffffff",
        toggle="moon",
    ),
    Theme(
        name="dark",
        foreground="#fafafa",
        muted="#a1a1a1",
        border="#404040",
        bar="#171717",
        window="#0a0a0a",
        toggle="sun",
    ),
)

# Lucide icons, as on the site.
ICONS = {
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "sun": (
        '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/>'
        '<path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/>'
        '<path d="M2 12h2"/><path d="M20 12h2"/>'
        '<path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/>'
    ),
    "moon": (
        '<path d="M20.985 12.486a9 9 0 1 1-9.473-9.472c.405-.022.617.46.402.803'
        'a6 6 0 0 0 8.268 8.268c.344-.215.825-.004.803.401"/>'
    ),
}


def all_text() -> tuple[str, str]:
    """The characters set in regular and in bold, for subsetting."""
    regular = "".join(TITLE)
    bold = ""
    for item in SCRIPT:
        if isinstance(item, Command):
            bold += item.text
        else:
            regular += "".join(item.lines)
    return regular, bold
