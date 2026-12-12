"""Tests del árbol decorativo.

Verifican que el SVG sea válido, pequeño, decorativo y reproducible, y que el
archivo commiteado coincida con lo que produce el generador. Si alguien edita
el SVG a mano y no el generador, el test falla.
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


def test_svg_lleva_sus_propios_estilos():
    # Se usa como <img>: las variables del sitio no llegan, así que el SVG
    # necesita su <style> con respaldos literales.
    svg = build_svg()
    assert "<style>" in svg
    assert "var(--link-color,#5cc98a)" in svg


def test_svg_tiene_estructura_de_arbol():
    svg = build_svg()
    assert svg.count("<path") >= 6
    assert svg.count('class="leaf"') >= 3
    for grupo in ("ground", "canopy", "trunk"):
        assert f'class="{grupo}"' in svg


def test_generador_es_determinista():
    assert build_svg() == build_svg()


def test_archivo_commiteado_coincide_con_el_generador():
    path = os.path.join(REPO, "assets", "images", "emergencia-arbol.svg")
    assert os.path.exists(path), "correr scripts/build_arbol_svg.py"
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == build_svg()
