#!/usr/bin/env python3
"""Gera theme.css = src/base.css (paleta) + src/temple.css (ornamentos) + SVGs embutidos."""
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent


def uri(w, h, body, extra=""):
    svg = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' {extra}>{body}</svg>"
    return f'url("data:image/svg+xml,{quote(svg, safe=" =:/,;.-()")}")'


def capital(fill, line):
    """Capitel jônico: ábaco e duas volutas."""
    def volute(cx):
        return (f"<circle cx='{cx}' cy='20' r='10' fill='{fill}' stroke='{line}'/>"
                f"<circle cx='{cx}' cy='20' r='6' fill='none' stroke='{line}'/>"
                f"<circle cx='{cx}' cy='20' r='2' fill='{line}'/>")
    return uri(56, 40,
        f"<rect x='1' y='1' width='54' height='6' fill='{fill}' stroke='{line}'/>"
        f"<rect x='5' y='7' width='46' height='7' fill='{fill}' stroke='{line}'/>"
        f"<rect x='10' y='14' width='36' height='20' fill='{fill}'/>"
        + volute(12) + volute(44) +
        f"<rect x='10' y='34' width='36' height='6' fill='{fill}' stroke='{line}'/>")


def base(fill, line):
    return uri(56, 30,
        f"<rect x='10' y='0' width='36' height='6' rx='3' fill='{fill}' stroke='{line}'/>"
        f"<rect x='7' y='6' width='42' height='9' rx='4.5' fill='{fill}' stroke='{line}'/>"
        f"<rect x='5' y='15' width='46' height='6' fill='{fill}' stroke='{line}'/>"
        f"<rect x='1' y='21' width='54' height='8' fill='{fill}' stroke='{line}'/>")


# Meandro grego (máscara: a cor vem do CSS)
MEANDER = uri(24, 16,
    "<path d='M0 15H24M0 1H24' stroke='black' stroke-width='1.4' fill='none'/>"
    "<path d='M2 15V4H21V12H8V8H15' stroke='black' stroke-width='2' fill='none'/>")


def laurel_half(flip):
    leaves = []
    for i in range(7):
        x, y = 62 - i * 8.5, 17 - (i ** 1.7) * 0.45
        for angle, dy in ((-35, -4), (30, 4)):
            leaves.append(f"<ellipse cx='{x:.1f}' cy='{y+dy:.1f}' rx='5.5' ry='2' "
                          f"transform='rotate({angle} {x:.1f} {y+dy:.1f})'/>")
    g = "".join(leaves) + "<path d='M68 18Q40 20 8 7' stroke='black' fill='none'/>"
    return f"<g transform='translate(140 0) scale(-1 1)'>{g}</g>" if flip else g


LAUREL = uri(140, 26, laurel_half(False) + laurel_half(True) + "<circle cx='70' cy='17' r='2.5'/>")


def temple():
    columns = "".join(
        f"<rect x='{x-2}' y='52' width='18' height='4'/><rect x='{x}' y='56' width='14' height='54'/>"
        f"<rect x='{x-2}' y='110' width='18' height='4'/>" for x in (22, 56, 90, 124, 158, 192))
    return uri(228, 132,
        "<path d='M114 2L220 38H8Z' fill='none' stroke='black' stroke-width='3'/>"
        "<circle cx='114' cy='24' r='6'/><rect x='10' y='40' width='208' height='9'/>"
        + columns + "<rect x='12' y='116' width='204' height='6'/><rect x='4' y='124' width='220' height='7'/>")


def mosaic():
    """Rosácea do grafo: anéis, meandro circular, estrela e coroa de louros."""
    c, out = 500, []
    for r, w in ((492, 2), (476, 1), (420, 1), (404, 3), (270, 1), (150, 2), (138, 1), (46, 2)):
        out.append(f"<circle cx='{c}' cy='{c}' r='{r}' stroke-width='{w}'/>")
    for i in range(48):  # meandro entre os raios 428 e 468
        out.append(f"<path transform='rotate({i*7.5} {c} {c})' stroke-width='3' "
                   f"d='M{c-27} {c-428}V{c-468}H{c+19}V{c-440}H{c-9}V{c-454}H{c+5}'/>")
    for i in range(16):  # estrela
        tip, side = (400, 34) if i % 4 == 0 else (268, 22) if i % 2 == 0 else (150, 12)
        turn = f"rotate({i*22.5} {c} {c})"
        out.append(f"<path transform='{turn}' d='M{c} {c-tip}L{c+side} {c-46}H{c}Z' fill='black' fill-opacity='.35'/>"
                   f"<path transform='{turn}' d='M{c} {c-tip}L{c-side} {c-46}H{c}'/>")
    for i in range(60):  # louros
        out.append(f"<g transform='rotate({i*6} {c} {c})' fill='black' stroke='none' fill-opacity='.6'>"
                   f"<ellipse cx='{c}' cy='{c-346}' rx='5' ry='17' transform='rotate(55 {c} {c-346})'/>"
                   f"<ellipse cx='{c+14}' cy='{c-330}' rx='5' ry='17' transform='rotate(125 {c+14} {c-330})'/></g>")
    return uri(1000, 1000, "".join(out), "fill='none' stroke='black'")


def noise(freq, r, g, b, alpha):
    """Textura de grão (pergaminho) ou veios (mármore)."""
    return uri(300, 300,
        f"<filter id='n' x='0' y='0' width='100%' height='100%'><feTurbulence type='fractalNoise' baseFrequency='{freq}' numOctaves='4' seed='7' "
        f"stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 {r} 0 0 0 0 {g} 0 0 0 0 {b} "
        f"0 0 0 {alpha} {-alpha * 0.42:.3f}'/></filter><rect width='300' height='300' filter='url(#n)'/>")


ASSETS = {
    "capital-dark": capital("#8d877c", "#3a352c"),
    "base-dark": base("#8d877c", "#3a352c"),
    "meander": MEANDER,
    "wreath": LAUREL,
    "temple": temple(),
    "mosaic": mosaic(),
    "grain": noise("0.035", 0.42, 0.28, 0.12, 0.28),
    "marble": noise("0.006 0.02", 0.62, 0.6, 0.55, 0.28),
}


def main():
    assets = "body {\n" + "".join(f"  --stoa-{k}: {v};\n" for k, v in ASSETS.items()) + "}\n"
    css = "\n".join([(ROOT / "src/base.css").read_text(), (ROOT / "src/temple.css").read_text(),
                     "/* ---------- SVGs gerados por build.py ---------- */\n" + assets])
    (ROOT / "theme.css").write_text(css)
    print(f"theme.css: {len(css) // 1024} KiB")


if __name__ == "__main__":
    main()
