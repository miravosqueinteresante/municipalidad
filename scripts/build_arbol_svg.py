#!/usr/bin/env python3
"""Genera el árbol isométrico decorativo de la página de la emergencia.

Lenguaje visual inspirado en @lucasmarkes/hairline (MIT, Lucas Marques):
trazo fino, relleno del color del fondo, tres tonos de línea y una base
cuadriculada isométrica. El código es propio: no se copia nada de la librería.

El dibujo es decorativo: no codifica datos, no lleva texto y queda oculto a
lectores de pantalla (aria-hidden).

Uso:
    python scripts/build_arbol_svg.py
"""

from __future__ import annotations

import math
import os

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(REPO_DIR, "assets", "images", "emergencia-arbol.svg")

CX = 200          # eje del tronco
GY = 250          # centro de la base isométrica
HALF_W = 120      # media anchura de la base
HALF_H = 60       # media altura de la base
DIV = 8           # divisiones de la grilla por lado


def f(v: float) -> str:
    """Número estable: 2 decimales, sin ceros de cola."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s or "0"


def line(x1, y1, x2, y2) -> str:
    return f"M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}"


def poly(points) -> str:
    head = f"M{f(points[0][0])} {f(points[0][1])}"
    return head + "".join(f"L{f(x)} {f(y)}" for x, y in points[1:]) + "Z"


def base_grid() -> str:
    """Grilla en coordenadas isométricas dentro del rombo.

    Un punto es C + a*e1 + b*e2, con e1=(W,H), e2=(W,-H) y a,b en [-0.5,0.5].
    Las líneas se dibujan a `a` constante y a `b` constante.
    """
    segs = []
    step = 1.0 / DIV
    n = DIV
    for i in range(1, n):
        t = -0.5 + i * step
        # a constante: b de -0.5 a 0.5
        x1 = CX + HALF_W * (t - 0.5)
        y1 = GY + HALF_H * (t + 0.5)
        x2 = CX + HALF_W * (t + 0.5)
        y2 = GY + HALF_H * (t - 0.5)
        segs.append(line(x1, y1, x2, y2))
        # b constante: a de -0.5 a 0.5
        x3 = CX + HALF_W * (-0.5 + t)
        y3 = GY + HALF_H * (0.5 + t)
        x4 = CX + HALF_W * (0.5 + t)
        y4 = GY + HALF_H * (-0.5 + t)
        segs.append(line(x3, y3, x4, y4))
    return "".join(segs)


def blob(cx, cy, rx, ry, n=16, squash=0.92) -> str:
    """Masa de copa: polígono de n lados con la base algo achatada."""
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        dy = math.sin(a) * ry * (squash if math.sin(a) > 0 else 1.0)
        pts.append((cx + math.cos(a) * rx, cy + dy))
    return poly(pts)


def build_svg() -> str:
    """Devuelve el SVG completo. Determinista: la misma entrada, los mismos bytes."""
    diamond = [
        (CX, GY - HALF_H),
        (CX + HALF_W, GY),
        (CX, GY + HALF_H),
        (CX - HALF_W, GY),
    ]

    # Tronco: prisma de dos caras y tapa, afinado hacia arriba.
    trunk_left = [(CX - 11, GY - 2), (CX - 7, 190), (CX, 186), (CX, GY - 6)]
    trunk_right = [(CX, GY - 6), (CX, 186), (CX + 7, 190), (CX + 11, GY - 2)]
    trunk_top = [(CX - 7, 190), (CX, 186), (CX + 7, 190), (CX, 194)]

    # Ramas: se dibujan antes de la copa, que tapa sus extremos.
    limbs = (
        line(CX, 190, 152, 162)
        + line(CX, 190, 250, 156)
        + line(CX, 188, CX, 130)
    )

    # Copa: cuatro masas superpuestas, la central al final.
    canopy = [
        blob(150, 164, 52, 34),
        blob(252, 160, 56, 36),
        blob(214, 178, 42, 26),
        blob(200, 122, 78, 50),
    ]

    # Brillo: arco superior en el color de enlace.
    highlight = '<path class="hl" d="M148 100A66 42 0 0 1 252 98"/>'

    # Sombra proyectada sobre la grilla.
    shadow = f'<ellipse class="sh" cx="{CX}" cy="{GY + 8}" rx="44" ry="14"/>'

    copa = "\n    ".join(f'<path class="leaf" d="{d}"/>' for d in canopy)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 320" width="400" height="320" role="presentation" aria-hidden="true" focusable="false">
  <!-- Árbol isométrico. Lenguaje visual inspirado en @lucasmarkes/hairline (MIT, Lucas Marques);
       geometría y código propios. Decorativo: no representa un conteo de árboles.
       Estilos propios con variables y respaldo literal: el archivo se usa como <img>,
       donde las variables del sitio no llegan. -->
  <style>
    .grid{{fill:none;stroke:var(--border-color,#2b322e);stroke-width:1;opacity:.55;vector-effect:non-scaling-stroke}}
    .edge{{fill:none;stroke:var(--border-color-strong,#3c453f);stroke-width:1.2;vector-effect:non-scaling-stroke}}
    .face{{fill:var(--surface-color,#1a1e1c);stroke:var(--border-color-strong,#3c453f);stroke-width:1.3;vector-effect:non-scaling-stroke}}
    .face--r{{fill:#171b19;stroke:#333c36}}
    .top{{fill:var(--surface-color,#1a1e1c);stroke:var(--border-color-strong,#3c453f);stroke-width:1.3;vector-effect:non-scaling-stroke}}
    .limb{{fill:none;stroke:#3c453f;stroke-width:1.4;stroke-linecap:round;vector-effect:non-scaling-stroke}}
    .leaf{{fill:var(--surface-color,#1a1e1c);stroke:var(--border-color-strong,#3c453f);stroke-width:1.5;vector-effect:non-scaling-stroke}}
    .hl{{fill:none;stroke:var(--link-color,#5cc98a);stroke-width:1.6;opacity:.8;stroke-linecap:round;vector-effect:non-scaling-stroke}}
    .sh{{fill:none;stroke:#2b322e;stroke-width:1.1;opacity:.7;vector-effect:non-scaling-stroke}}
  </style>
  <g class="ground">
    <path class="grid" d="{base_grid()}"/>
    <path class="edge" d="{poly(diamond)}"/>
    {shadow}
  </g>
  <g class="trunk">
    <path class="face" d="{poly(trunk_left)}"/>
    <path class="face face--r" d="{poly(trunk_right)}"/>
    <path class="top" d="{poly(trunk_top)}"/>
    <path class="limb" d="{limbs}"/>
  </g>
  <g class="canopy">
    {copa}
    {highlight}
  </g>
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
