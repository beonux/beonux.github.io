"""Colours, icons and SVG parts for the guides' diagrams, after DIAGRAM-STANDARD.md."""

from html import escape

FONT = "system-ui,-apple-system,'Segoe UI',Roboto,sans-serif"
CARD = (296, 72)
STATE = (164, 60)

# Each role: card surface, border, and the two ends of the icon tile.
THEMES = {
    "light": {
        "ink": "#0F172A",
        "soft": "#334155",
        "line": "#475569",
        "paper": "#FFFFFF",
        "ingress": ("#E8F0FE", "#1D4ED8", "#2563EB", "#1E40AF"),
        "control": ("#FEF3E2", "#9A4A00", "#B45309", "#8A3F06"),
        "security": ("#E7F6EC", "#166534", "#15803D", "#14532D"),
        "storage": ("#EEF2F6", "#334155", "#475569", "#1E293B"),
        "alert": ("#FDECEC", "#B42318", "#C42B1E", "#8F1D13"),
    },
    "dark": {
        "ink": "#F8FAFC",
        "soft": "#D5DDE8",
        "line": "#B6C2D2",
        "paper": "#1E232D",
        "ingress": ("#182233", "#8AB0FA", "#2563EB", "#1E40AF"),
        "control": ("#261E15", "#E8AE66", "#B45309", "#8A3F06"),
        "security": ("#14261D", "#6BCB97", "#15803D", "#14532D"),
        "storage": ("#1E232B", "#A5B3C6", "#475569", "#334155"),
        "alert": ("#32181A", "#F5978E", "#C42B1E", "#8F1D13"),
    },
}

# Drawn for this site on a 24 by 24 grid, as strokes.
ICONS = {
    "download": "M12 4v11M7 10.5l5 5 5-5M5 20h14",
    "shield": "M12 3l7.5 3v5.5c0 4.6-3.1 8-7.5 9.5-4.4-1.5-7.5-4.9-7.5-9.5V6zM8.8 12l2.3 2.3 4.2-4.5",
    "usb": "M8 9V4h8v5M6 9h12v8a3 3 0 0 1-3 3H9a3 3 0 0 1-3-3zM10.5 6.3v.1M13.5 6.3v.1",
    "power": "M12 3.5v8M7 6.8a7.5 7.5 0 1 0 10 0",
    "desktop": "M3.5 5h17v11h-17zM9 20h6M12 16v4",
    "note": "M6 3.5h9l4 4v13H6zM15 3.5v4h4M9 12h7M9 16h5",
    "laptop": "M5 5.5h14v10H5zM2.5 19h19",
    "chip": "M7 7h10v10H7zM10 3.5V7M14 3.5V7M10 17v3.5M14 17v3.5M3.5 10H7M3.5 14H7M17 10h3.5M17 14h3.5",
    "lock": "M5.5 11h13v9h-13zM8 11V8a4 4 0 0 1 8 0v3M12 14.5v2",
    "sound": "M4 9.5v5h3.5L12 18.5v-13L7.5 9.5zM15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11",
    "person": "M12 4a3.8 3.8 0 1 1 0 7.6A3.8 3.8 0 0 1 12 4zM4.5 20.5c.6-4 3.6-6 7.5-6s6.9 2 7.5 6",
    "key": "M8 11.5a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM11 12.7L19.5 4.2M16 7.7l3 3",
    "window": "M3.5 5h17v14h-17zM3.5 9h17M6.5 7v.1M9 7v.1",
    "keyboard": "M3 7h18v10.5H3zM6.5 10.5v.1M10 10.5v.1M14 10.5v.1M17.5 10.5v.1M8 14.2h8",
    "search": "M10.5 4a6.5 6.5 0 1 1 0 13 6.5 6.5 0 0 1 0-13zM15.3 15.3L20.5 20.5",
    "enter": "M19.5 5v7.5h-14M9.5 8.5l-4 4 4 4",
}


def text(x, y, words, colour, *, size=16, weight=700, anchor="start"):
    """Write one line of real text."""
    return (
        f'<text x="{x:g}" y="{y:g}" fill="{colour}" font-size="{size}" font-weight="{weight}" '
        f'text-anchor="{anchor}">{escape(words, quote=False)}</text>'
    )


def tile(x, y, icon, role):
    """Draw the 44-pixel icon tile with its white 22-pixel icon."""
    return (
        f'<rect x="{x:g}" y="{y:g}" width="44" height="44" rx="12" fill="url(#{role})"/>'
        f'<path transform="translate({x + 11:g} {y + 11:g}) scale(.9167)" d="{ICONS[icon]}" fill="none" stroke="#FFF" '
        'stroke-width="2.15" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def card(centre, node, theme):
    """Draw an icon card: a bold name over one line of detail."""
    (cx, cy), (width, height) = centre, CARD
    x, y, colours = cx - width / 2, cy - height / 2, THEMES[theme]
    surface, border = colours[node["role"]][:2]
    return (
        f'<rect x="{x:g}" y="{y:g}" width="{width}" height="{height}" rx="16" fill="{surface}" stroke="{border}" stroke-width="1.5"/>'
        + tile(x + 16, y + 14, node["id"], node["role"])
        + text(x + 76, y + 32, node["name"], colours["ink"])
        + text(x + 76, y + 53, node["detail"], colours["soft"], size=13.5, weight=450)
    )


def state(centre, node, theme):
    """Draw a state: a bold name over one line of detail, both centred."""
    (cx, cy), (width, height) = centre, STATE
    colours = THEMES[theme]
    surface, border = colours[node["role"]][:2]
    return (
        f'<rect x="{cx - width / 2:g}" y="{cy - height / 2:g}" width="{width}" height="{height}" rx="16" '
        f'fill="{surface}" stroke="{border}" stroke-width="1.5"/>'
        + text(cx, cy - 4, node["name"], colours["ink"], anchor="middle")
        + text(cx, cy + 17, node["detail"], colours["soft"], size=13.5, weight=450, anchor="middle")
    )


def arrow_head(theme):
    """Define the arrow head once, in the colour of the lines."""
    return (
        '<marker id="head" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M0 0L10 5L0 10z" fill="{THEMES[theme]["line"]}"/></marker>'
    )


def gradients(roles, theme):
    """Define the icon tile fill of each role in use."""
    return "".join(
        f'<linearGradient id="{role}" x2="1" y2="1"><stop stop-color="{THEMES[theme][role][2]}"/>'
        f'<stop offset="1" stop-color="{THEMES[theme][role][3]}"/></linearGradient>'
        for role in sorted(roles)
    )


def document(box, title, defs, parts):
    """Wrap the parts in one accessible SVG file."""
    x, y, width, height = box
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="t" width="{width:g}" height="{height:g}" '
        f'viewBox="{x:g} {y:g} {width:g} {height:g}" font-family="{FONT}"><title id="t">{escape(title, quote=False)}</title>'
        f"<defs>{defs}</defs>{''.join(parts)}</svg>\n"
    )
