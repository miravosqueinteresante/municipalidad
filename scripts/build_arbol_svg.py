#!/usr/bin/env python3
"""Genera la escena isométrica de la portada de la emergencia.

El reposo es el dibujo completo: vereda, poste, tres cables y un árbol de pie.
Al pasar el puntero, el árbol se inclina sobre los cables y los cables ceden.
La interacción es CSS (en `_sass/monophase/_components.scss`); el SVG solo
aporta los grupos y las clases.

Lenguaje visual inspirado en @lucasmarkes/hairline (MIT, Lucas Marques):
trazo fino, relleno del color del fondo, tres tonos de línea y base isométrica.
El código es propio.

Se emite como include de Jekyll (`_includes/emergencia-arbol.svg`) para poder
animar partes con CSS. Nunca lleva `<style>`: en un SVG inline se filtraría al
documento entero.

Uso:
    python scripts/build_arbol_svg.py
"""

from __future__ import annotations

import math
import os

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(REPO_DIR, "_includes", "emergencia-arbol.svg")

# Punto de giro del árbol: la base del tronco sobre la vereda.
PIVOT = (300, 268)


def f(v: float) -> str:
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s or "0"


def line(x1, y1, x2, y2) -> str:
    return f"M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}"


def curve(x1, y1, cx, cy, x2, y2) -> str:
    return f"M{f(x1)} {f(y1)}Q{f(cx)} {f(cy)} {f(x2)} {f(y2)}"


def poly(points) -> str:
    head = f"M{f(points[0][0])} {f(points[0][1])}"
    return head + "".join(f"L{f(x)} {f(y)}" for x, y in points[1:]) + "Z"


def blob(cx, cy, rx, ry, n=16, squash=0.92) -> str:
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        dy = math.sin(a) * ry * (squash if math.sin(a) > 0 else 1.0)
        pts.append((cx + math.cos(a) * rx, cy + dy))
    return poly(pts)


def vereda() -> str:
    """Banda de vereda con juntas y cordón."""
    slab = poly([(16, 252), (392, 252), (404, 296), (-4, 296)])
    juntas = "".join(
        line(x, 252, x - 14, 296) for x in (90, 190, 290)
    )
    return (
        f'<path class="calle" d="{slab}"/>'
        f'<path class="junta" d="{juntas}"/>'
        f'<path class="cordón" d="{line(-4, 296, 404, 296)}"/>'
    )


def poste() -> str:
    """Poste de tendido eléctrico con cruceta y tres aisladores."""
    cara_izq = [(73, 268), (76, 96), (80, 92), (80, 264)]
    cara_der = [(80, 264), (80, 92), (84, 96), (87, 268)]
    tapa = [(76, 96), (80, 92), (84, 96), (80, 100)]
    cruceta = poly([(52, 108), (108, 108), (108, 114), (52, 114)])
    aisladores = "".join(
        f'<path class="aislador" d="{poly([(x, 104), (x + 4, 108), (x, 112), (x - 4, 108)])}"/>'
        for x in (58, 80, 102)
    )
    sombra = '<ellipse class="sombra" cx="80" cy="272" rx="15" ry="6"/>'
    return (
        f'{sombra}<g class="poste">'
        f'<path class="cara" d="{poly(cara_izq)}"/>'
        f'<path class="cara cara--r" d="{poly(cara_der)}"/>'
        f'<path class="tapa" d="{poly(tapa)}"/>'
        f'<path class="brazo" d="{cruceta}"/>{aisladores}'
        f'</g>'
    )


def cables() -> str:
    """Tres cables desde el poste hasta el borde derecho, en dos estados.

    En reposo cuelgan apenas; con el árbol encima, el punto de control baja.
    El cruce entre ambos estados es una transición de opacidad en CSS.
    """
    alturas = (112, 122, 132)
    rest = "".join(curve(98, y, 250, y + 6, 400, y) for y in alturas)
    sag = "".join(curve(98, y, 205, y + 26, 400, y) for y in alturas)
    return (
        f'<path class="cables cables--rest" d="{rest}"/>'
        f'<path class="cables cables--sag" d="{sag}"/>'
    )


def arbol() -> str:
    """Árbol de pie. Todo el grupo gira sobre la base del tronco."""
    bx = PIVOT[0]
    trunk_left = [(bx - 9, 268), (bx - 6, 214), (bx, 210), (bx, 264)]
    trunk_right = [(bx, 264), (bx, 210), (bx + 6, 214), (bx + 9, 268)]
    trunk_top = [(bx - 6, 214), (bx, 210), (bx + 6, 214), (bx, 218)]
    limbs = (
        line(bx, 212, 258, 178)
        + line(bx, 212, 342, 174)
        + line(bx, 210, bx, 152)
    )
    copa = "".join(
        f'<path class="hoja" d="{blob(*args)}"/>'
        for args in ((258, 172, 50, 30), (342, 168, 52, 32), (330, 186, 38, 22), (300, 120, 64, 44))
    )
    brillo = '<path class="hoja-brillo" d="M246 106A58 36 0 0 1 356 104"/>'
    sombra = f'<ellipse class="sombra" cx="{bx}" cy="272" rx="42" ry="10"/>'
    return (
        f'<g class="arbol">'
        f'{sombra}'
        f'<path class="cara" d="{poly(trunk_left)}"/>'
        f'<path class="cara cara--r" d="{poly(trunk_right)}"/>'
        f'<path class="tapa" d="{poly(trunk_top)}"/>'
        f'<path class="rama" d="{limbs}"/>'
        f'<g class="copa">{copa}{brillo}</g>'
        f'</g>'
    )


def build_svg() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 320" class="arbol-escena" role="presentation" aria-hidden="true" focusable="false">
  <!-- Vereda, poste y árbol. Lenguaje visual inspirado en @lucasmarkes/hairline
       (MIT, Lucas Marques); geometría y código propios. Decorativo: no
       representa un conteo de árboles ni afirma una causa. -->
  <g class="suelo">{vereda()}</g>
  {arbol()}
  {cables()}
  {poste()}
</svg>
"""


def main() -> int:
    svg = build_svg()
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(svg)
    print("OK: %s (%d bytes)" % (OUT_PATH, len(svg.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
