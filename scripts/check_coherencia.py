#!/usr/bin/env python3
"""Coherencia de las cifras de arbolado entre páginas.

El sitio usa dos unidades distintas y no intercambiables:

  * 1.306 — categoría individual «poda de árboles en la vía pública»;
  * 1.982 — núcleo de servicio: poda + destronque.

Una página que cita una de las dos tiene que nombrarla bien. Este control
falla si el número aparece sin la palabra que lo define en su vecindad.

Uso:
    python scripts/check_coherencia.py
"""

from __future__ import annotations

import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(REPO, "_site")

PAGINAS = {
    "portada": "index.html",
    "informe": os.path.join("informe", "index.html"),
    "emergencia": os.path.join("emergencia-2026", "index.html"),
    "taxonomía": os.path.join("emergencia-2026", "taxonomia", "index.html"),
}

# cifra -> palabras que deben aparecer cerca para que la etiqueta sea correcta
REGLAS = {
    "1.982": ("destronque",),
    "1.306": ("poda",),
}

VENTANA = 320


def texto_plano(html: str) -> str:
    sin_tags = re.sub(r"<[^>]+>", " ", html)
    sin_scripts = re.sub(r"\s+", " ", sin_tags)
    return sin_scripts


def revisar_datos(fallas: list[str]) -> dict:
    path = os.path.join(REPO, "_data", "arbolado.json")
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    titular = data["titular"]
    servicio = next(g for g in data["grupos"] if g["grupo"] == "servicio")

    if titular["total"] != 1306:
        fallas.append(f"arbolado.json: el titular cambió a {titular['total']}")
    if servicio["total"] != 1982:
        fallas.append(f"arbolado.json: el núcleo de servicio cambió a {servicio['total']}")
    if servicio["total"] != titular["total"] + 676:
        fallas.append("arbolado.json: el núcleo ya no es poda + destronque")

    return data


def revisar_pagina(nombre: str, rel: str, fallas: list[str]) -> None:
    path = os.path.join(SITE, rel)
    if not os.path.exists(path):
        fallas.append(f"falta {rel} (correr jekyll build)")
        return
    with open(path, encoding="utf-8") as fh:
        texto = texto_plano(fh.read())

    for cifra, claves in REGLAS.items():
        for m in re.finditer(re.escape(cifra), texto):
            ventana = texto[max(0, m.start() - VENTANA): m.end() + VENTANA].lower()
            if not any(k in ventana for k in claves):
                fallas.append(
                    f"{nombre}: «{cifra}» aparece sin {'/'.join(claves)} cerca"
                )


def main() -> int:
    fallas: list[str] = []
    revisar_datos(fallas)
    for nombre, rel in PAGINAS.items():
        revisar_pagina(nombre, rel, fallas)

    print("== COHERENCIA DE CIFRAS DE ARBOLADO ==")
    if fallas:
        for f in fallas:
            print(f"FALLA: {f}")
        return 1
    print("OK: 1.306 y 1.982 aparecen con su etiqueta en las cuatro páginas.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
