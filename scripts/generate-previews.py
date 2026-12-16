#!/usr/bin/env python3
"""Generate derived brand assets from products.json and tokens/colors.json.

Writes:
  assets/previews/<id>.svg and .png   social preview, 1280 x 640
  assets/previews/palette.svg         colour palette shown in README.md
  assets/icons/<id>-dark.svg          white variant of the product icon

Setup:  python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements.txt
Usage:  .venv/bin/python scripts/generate-previews.py [product-id ...]
"""
import json
import re
import sys
from pathlib import Path

import resvg_py
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONT = TTFont(ROOT / "scripts/fonts/Inter-Bold.ttf")
CMAP, GLYPHS, UPM = FONT.getBestCmap(), FONT.getGlyphSet(), FONT["head"].unitsPerEm

TRACKING = -0.036           # letter spacing in em, matches the approved previews
TITLE_X, TITLE_Y, TITLE_SIZE, TITLE_MIN = 76, 371, 125, 88
SUBTITLE_X, SUBTITLE_Y, SUBTITLE_SIZE, SUBTITLE_MIN = 84, 465, 46, 34
TEXT_RIGHT = 860            # the icon card starts at x = 900


def glyph(char):
    if ord(char) not in CMAP:
        sys.exit(f"ERROR: the font has no glyph for {char!r}")
    return GLYPHS[CMAP[ord(char)]]


def text_width(text, size):
    return sum(glyph(c).width * size / UPM + TRACKING * size for c in text)


def outline(text, x, y, size):
    """Return the text as SVG paths, so the file does not depend on fonts."""
    out, scale = [], size / UPM
    for char in text:
        pen = SVGPathPen(GLYPHS)
        glyph(char).draw(pen)
        if pen.getCommands():
            out.append(f'<path transform="translate({x:.3f} {y}) scale({scale:.10g} {-scale:.10g})" d="{pen.getCommands()}"/>')
        x += glyph(char).width * scale + TRACKING * size
    return "".join(out)


def fit(text, x, size, minimum, label):
    """Shrink the text until it fits left of the icon card; fail when it cannot."""
    while text_width(text, size) > TEXT_RIGHT - x:
        size -= 1
        if size < minimum:
            sys.exit(f"ERROR: {label} {text!r} does not fit even at {minimum}px, use a shorter one")
    return size


def svg_body(path):
    """Content of an SVG file without the root element and its title."""
    text = path.read_text()
    return re.search(r"<svg[^>]*>(?:<title>.*?</title>)?(.*)</svg>", text, re.S).group(1)


def preview(product):
    icon = ROOT / f"assets/icons/{product['id']}.svg"
    if not icon.exists():
        sys.exit(f"ERROR: missing icon {icon.relative_to(ROOT)}")
    (ROOT / f"assets/icons/{product['id']}-dark.svg").write_text(icon.read_text().replace("#142B49", "#FFFFFF"))

    title_size = fit(product["name"], TITLE_X, TITLE_SIZE, TITLE_MIN, "name")
    subtitle_size = fit(product["subtitle"], SUBTITLE_X, SUBTITLE_SIZE, SUBTITLE_MIN, "subtitle")
    values = {
        "name": f"Redmine Friendly {product['name']}",
        "logo": svg_body(ROOT / "assets/logos/logo-dark.svg"),
        "icon": svg_body(icon),
        "title": outline(product["name"], TITLE_X, TITLE_Y, title_size),
        "subtitle": outline(product["subtitle"], SUBTITLE_X, SUBTITLE_Y, subtitle_size),
    }
    svg = (ROOT / "templates/social-preview.svg").read_text()
    for key, value in values.items():
        svg = svg.replace("{{" + key + "}}", value)
    target = ROOT / f"assets/previews/{product['id']}.svg"
    target.write_text(svg)
    target.with_suffix(".png").write_bytes(bytes(resvg_py.svg_to_bytes(svg_string=svg)))
    print(f"{product['id']}: title {title_size}px, subtitle {subtitle_size}px")


def palette():
    colors = json.loads((ROOT / "tokens/colors.json").read_text())["color"]
    width, height, cells = 1200, 320, []
    for i, (name, token) in enumerate(colors.items()):
        value = token["$value"]
        x, y = (i % 4) * 300, (i // 4) * 160
        light = sum(int(value[k:k + 2], 16) for k in (1, 3, 5)) > 380
        ink = "#142B49" if light else "#FFFFFF"
        label = name.replace("-", " ").title()
        cells.append(f'<rect x="{x}" y="{y}" width="300" height="160" fill="{value}"/><g fill="{ink}">'
                     f"{outline(label, x + 24, y + 104, 24)}{outline(value, x + 24, y + 134, 18)}</g>")
    frame = f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" fill="none" stroke="#52647A" stroke-opacity=".35"/>'
    (ROOT / "assets/previews/palette.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">'
        f"<title>Redmine Friendly colour palette</title>{''.join(cells)}{frame}</svg>\n")


def main():
    products = json.loads((ROOT / "products.json").read_text())["products"]
    wanted = set(sys.argv[1:])
    unknown = wanted - {p["id"] for p in products}
    if unknown:
        sys.exit(f"ERROR: unknown product id: {', '.join(sorted(unknown))}")
    for product in products:
        if not wanted or product["id"] in wanted:
            preview(product)
    palette()


if __name__ == "__main__":
    main()
