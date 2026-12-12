"""Tests de la escena decorativa.

Verifican que el SVG sea válido, decorativo, reproducible y que contenga las
piezas que la interacción CSS necesita: el grupo que gira y los dos estados de
los cables. Si alguien edita el SVG a mano y no el generador, el test falla.
"""

import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts"))

from build_arbol_svg import build_svg  # noqa: E402


def test_svg_es_valido_y_pequeno():
    svg = build_svg()
    assert svg.lstrip().startswith("<svg")
    assert 'viewBox="0 0 400 320"' in svg
    assert len(svg.encode("utf-8")) < 20_000


def test_svg_es_decorativo():
    svg = build_svg()
    assert 'aria-hidden="true"' in svg
    assert 'focusable="false"' in svg
    assert "<text" not in svg
    assert "<script" not in svg


def test_svg_no_lleva_estilos_propios():
    # Inline en la página: un <style> dentro del SVG se filtraría al documento.
    assert "<style>" not in build_svg()


def test_svg_tiene_las_piezas_de_la_escena():
    svg = build_svg()
    for clase in ("suelo", "poste", "arbol", "copa", "calle", "cordón"):
        assert f'class="{clase}"' in svg, clase


def test_cables_en_dos_estados():
    svg = build_svg()
    assert 'cables--rest' in svg
    assert 'cables--sag' in svg
    # Tres cables en cada estado.
    assert svg.count("Q") >= 6


def test_generador_es_determinista():
    assert build_svg() == build_svg()


def test_include_commiteado_coincide_con_el_generador():
    path = os.path.join(REPO, "_includes", "emergencia-arbol.svg")
    assert os.path.exists(path), "correr scripts/build_arbol_svg.py"
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == build_svg()
