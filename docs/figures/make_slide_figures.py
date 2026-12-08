"""Genereert varianten van figuur 1 voor de slides "From crate to tray",
en het bovenaanzicht van een Growy-bakje voor de slide "What is a pass?".

Per stap staat de actieve module in kleur en de rest in lichtgrijs.
Gebruik: python3 make_slide_figures.py  -> schrijft svg/slides/*.svg en png/slides/*.png
"""

import math
import os
import random
import subprocess

from make_figures import CARD, FONT, GREEN, GREEN_FILL, GREY, INK, arrow_markers, fig1_parts

# Uitsnede zonder legenda, nummers en voetnoot.
VIEW = (40, 60, 1180, 990)

# Variant -> onderdelen in kleur. "floor" staat altijd in kleur.
VARIANTS = {
    "s0_grey": [],
    "s0_ends": ["crate", "trays"],
    "s1_pick_up": ["crate", "trunk"],
    "s2_release": ["chamber", "valve"],
    "s3_divide": ["branching"],
    "s4_weigh_fill": ["buckets", "trays"],
    "s5_all": ["crate", "trunk", "chamber", "valve", "branching", "buckets", "trays"],
}

# Ingezoomde uitsneden (x, y, w, h, verhouding 1.6 : 1) voor de rijen op "Tested from tray to crate".
CROPS = {
    "c4_weigh_fill": ("s4_weigh_fill", (660, 720, 550, 344)),
    "c3_divide": ("s3_divide", (604, 430, 656, 410)),
    "c1_pick_up": ("s1_pick_up", (70, 700, 560, 350)),
}

MODULES = ["crate", "trunk", "chamber", "valve", "branching", "buckets", "trays"]

GREY_FILTER = (
    '<filter id="grey"><feColorMatrix type="saturate" values="0"/></filter>'
)


def slide_svg(lit, lang="en", view=VIEW):
    parts = fig1_parts(lang)
    body = ["".join(parts["floor"])]
    for name in MODULES:
        content = "".join(parts[name])
        if name in lit:
            body.append(f'<g id="{name}">{content}</g>')
        else:
            body.append(f'<g id="{name}" filter="url(#grey)" opacity="0.22">{content}</g>')
    x, y, w, h = view
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{x} {y} {w} {h}">'
            f'{arrow_markers()}<defs>{GREY_FILTER}</defs>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white"/>{"".join(body)}</svg>\n')


# Kleur van de nummers op de slide "What is a pass?" (accentkleur van de deck).
MARKER = "#ED6845"


def tray_svg():
    """Bovenaanzicht van een gevuld Growy-bakje (62 x 175 mm, sealrand 8 mm), schaal 4 px/mm.

    Nummers 1-4 horen bij de vier checks op de slide: gewicht, sealrand, takjes, schade.
    """
    k = 4
    rim, ow, ol = 8 * k, 62 * k, 175 * k
    x0, y0 = 120, 80
    ix0, iy0, ix1, iy1 = x0 + rim, y0 + rim, x0 + rim + ow, y0 + rim + ol
    w, h = x0 + 2 * rim + ow + 70, y0 + 2 * rim + ol + 90
    out = []
    # Bakje: sealrand rondom, opening binnenin.
    out.append(f'<rect x="{x0}" y="{y0}" width="{ow + 2 * rim}" height="{ol + 2 * rim}" rx="6" '
               f'fill="{CARD}" stroke="{GREY}" stroke-width="2.5"/>')
    out.append(f'<rect x="{ix0}" y="{iy0}" width="{ow}" height="{ol}" fill="#dcc7a0" stroke="{GREY}" stroke-width="2"/>')
    # Microgreens: paren zaadlobben, met vrije ruimte tot de sealrand.
    rnd = random.Random(11)
    pad = 18
    for _ in range(230):
        cx = rnd.uniform(ix0 + pad, ix1 - pad)
        cy = rnd.uniform(iy0 + pad, iy1 - pad)
        a = rnd.uniform(0, 180)
        for side in (-1, 1):
            dx = side * 9 * math.cos(math.radians(a))
            dy = side * 9 * math.sin(math.radians(a))
            out.append(f'<ellipse cx="{cx + dx:.1f}" cy="{cy + dy:.1f}" rx="10" ry="5.5" '
                       f'transform="rotate({a:.0f} {cx + dx:.1f} {cy + dy:.1f})" '
                       f'fill="{GREEN_FILL}" stroke="{GREEN}" stroke-width="1.6"/>')
    # Maatlijnen.
    def dim(xa, ya, xb, yb):
        out.append(f'<line x1="{xa}" y1="{ya}" x2="{xb}" y2="{yb}" stroke="{INK}" stroke-width="2" '
                   f'marker-start="url(#dimarrow)" marker-end="url(#dimarrow)"/>')
    dim(ix0, y0 - 28, ix1, y0 - 28)
    out.append(f'<text x="{(ix0 + ix1) / 2}" y="{y0 - 40}" text-anchor="middle" font-family="{FONT}" '
               f'font-size="30" fill="{INK}">62 mm</text>')
    dim(x0 - 28, iy0, x0 - 28, iy1)
    tx = x0 - 42
    out.append(f'<text x="{tx}" y="{(iy0 + iy1) / 2}" text-anchor="middle" font-family="{FONT}" font-size="30" '
               f'fill="{INK}" transform="rotate(-90 {tx} {(iy0 + iy1) / 2})">175 mm</text>')
    # Sealrand: label onder het bakje met een lijn naar de rand.
    ry = iy1 + rim / 2
    out.append(f'<line x1="{ix1 - 40}" y1="{ry}" x2="{ix1 - 70}" y2="{iy1 + rim + 34}" stroke="{INK}" stroke-width="2"/>')
    out.append(f'<circle cx="{ix1 - 40}" cy="{ry}" r="4" fill="{INK}"/>')
    out.append(f'<text x="{ix1 - 70}" y="{iy1 + rim + 64}" text-anchor="end" font-family="{FONT}" font-size="30" '
               f'fill="{INK}">8 mm sealing rim</text>')
    # Nummers 1-4.
    for n, (mx, my) in enumerate([((ix0 + ix1) / 2, (iy0 + iy1) / 2),
                                  (ix1 + rim / 2, iy0 + 170),
                                  ((ix0 + ix1) / 2, iy0),
                                  (ix0 + 70, iy1 - 150)], start=1):
        out.append(f'<circle cx="{mx}" cy="{my}" r="27" fill="{MARKER}" stroke="white" stroke-width="5"/>')
        out.append(f'<text x="{mx}" y="{my + 11}" text-anchor="middle" font-family="{FONT}" font-size="32" '
                   f'font-weight="bold" fill="white">{n}</text>')
    defs = ('<defs><marker id="dimarrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" '
            f'orient="auto-start-reverse"><path d="M0,1 L10,5 L0,9 z" fill="{INK}"/></marker></defs>')
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{defs}<rect width="{w}" height="{h}" fill="white"/>{"".join(out)}</svg>\n')


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    svg_dir = os.path.join(here, "svg", "slides")
    png_dir = os.path.join(here, "png", "slides")
    os.makedirs(svg_dir, exist_ok=True)
    os.makedirs(png_dir, exist_ok=True)
    for name, lit in VARIANTS.items():
        svg_path = os.path.join(svg_dir, f"{name}.svg")
        with open(svg_path, "w", encoding="utf-8") as f:
            f.write(slide_svg(lit))
        subprocess.run(["inkscape", svg_path, "--export-type=png", "--export-width=2360",
                        f"--export-filename={os.path.join(png_dir, name + '.png')}"],
                       check=True, capture_output=True)
    for name, (variant, view) in CROPS.items():
        svg_path = os.path.join(svg_dir, f"{name}.svg")
        with open(svg_path, "w", encoding="utf-8") as f:
            f.write(slide_svg(VARIANTS[variant], view=view))
        subprocess.run(["inkscape", svg_path, "--export-type=png", "--export-width=960", "--export-background=white",
                        f"--export-filename={os.path.join(png_dir, name + '.png')}"],
                       check=True, capture_output=True)
    svg_path = os.path.join(svg_dir, "s6_tray.svg")
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(tray_svg())
    subprocess.run(["inkscape", svg_path, "--export-type=png", "--export-width=1200",
                    f"--export-filename={os.path.join(png_dir, 's6_tray.png')}"],
                   check=True, capture_output=True)
    print("ok")
