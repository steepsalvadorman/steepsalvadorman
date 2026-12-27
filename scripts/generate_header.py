#!/usr/bin/env python3
"""Generates the README header in both languages, for light and dark themes.

    python scripts/generate_header.py

The curve is the step response of a scale settling on a stable reading.
"""
from math import cos, exp
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
W, H = 1000, 200
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

THEMES = {
    "light": {"text": "#1f2328", "muted": "#59636e", "line": "#d1d9e0", "accent": "#0969da"},
    "dark": {"text": "#f0f6fc", "muted": "#9198a1", "line": "#3d444d", "accent": "#4493f8"},
}
ROLES = {
    "en": ("Systems Engineer", "Backend · Test automation · Industrial systems"),
    "es": ("Ingeniero de Sistemas", "Backend · Automatización de pruebas · Sistemas industriales"),
}


def curve(x0, x1, base, target):
    points = []
    for i in range(121):
        t = i / 120 * 9
        y = base + (target - base) * (1 - exp(-0.62 * t) * cos(2.6 * t))
        points.append(f"{x0 + (x1 - x0) * i / 120:.1f},{y:.1f}")
    return " ".join(points)


def header(lang, theme):
    c, (role, focus) = THEMES[theme], ROLES[lang]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Steep Salvador, {role}">
<title>Steep Salvador, {role}</title>
<g font-family="{FONT}">
<text x="2" y="76" font-size="60" font-weight="700" letter-spacing="-1.5" fill="{c['text']}">Steep Salvador</text>
<text x="4" y="122" font-size="27" font-weight="600" fill="{c['text']}">{role}</text>
<text x="4" y="157" font-size="22" fill="{c['muted']}">{focus}</text>
</g>
<line x1="690" x2="998" y1="72" y2="72" stroke="{c['line']}" stroke-width="1.5" stroke-dasharray="4 6"/>
<polyline points="690,150 {curve(720, 994, 150, 72)}" fill="none" stroke="{c['accent']}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>
<circle cx="994" cy="72" r="5" fill="{c['accent']}"/>
<line x1="0" x2="{W}" y1="198" y2="198" stroke="{c['line']}" stroke-width="1.5"/>
</svg>
"""


for lang in ROLES:
    for theme in THEMES:
        path = OUT / lang / f"header-{theme}.svg"
        path.write_text(header(lang, theme), encoding="utf-8", newline="\n")
        print(path.relative_to(OUT.parent))
