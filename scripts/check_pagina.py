#!/usr/bin/env python3
"""Verificación previa al push de la página /emergencia-2026/.

Controla lo que se puede controlar sin un lector humano:
  a) los tres archivos de datos tienen las claves requeridas;
  b) las URLs externas de la página responden (200/403/429; 404/410 fallan);
  c) la página declara last_modified_at y la fecha de corte;
  d) no promete trámites futuros ni expedientes;
  e) las cifras de fallecidos van junto a su fuente;
  f) no hay adjetivos calificativos sobre personas;
  g) el Markdown no hardcodea cifras de arbolado.

No reemplaza la prueba de lectura política (Task 3.3).

Uso:
    python scripts/check_pagina.py
    python scripts/check_pagina.py --sin-red   # omite el chequeo de URLs
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGINA = os.path.join(REPO, "emergencia-2026.markdown")
TAXO = os.path.join(REPO, "emergencia-2026-taxonomia.markdown")
SITIO = os.path.join(REPO, "_site", "emergencia-2026", "index.html")

REQUIRED = {
    "_data/reclamos.json": ("_meta", "kpis", "por_anio", "por_categoria", "por_dependencia"),
    "_data/arbolado.json": ("_meta", "grupos", "titular", "administraciones", "total_registros_arbolado"),
    "_data/emergencia.json": ("_meta", "espera", "cierre", "cobertura_finalizados"),
}

# Cifras que la página NO debe escribir a mano: tienen que venir de _data.
CIFRAS_PROHIBIDAS = (
    "1306", "1.306", "1982", "1.982", "3776", "3.776", "5264", "5.264",
    "750", "1890", "1.890", "51,2", "2,1", "11,6", "0,8", "95,6", "88,4", "57,0", "21,2",
)

PROMESAS = (
    "pendiente de expediente",
    "en trámite",
    "en tramite",
    "se solicitará",
    "se solicitara",
    "solicitaremos",
    "a la espera de",
)

# Adjetivos o fórmulas que la nota no puede usar sobre personas o gestiones.
LISTA_NEGRA = (
    "inepto",
    "inepta",
    "cómplice",
    "complice",
    "corrupto",
    "corrupta",
    "tragedia anunciada",
    "desastre de gestión",
    "desastre de gestion",
    "inoperante",
    "incompetente",
)

ALLOW_HTTP = {403, 429}


def leer(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def fallas_datos(fallas):
    for rel, claves in REQUIRED.items():
        path = os.path.join(REPO, rel)
        if not os.path.exists(path):
            fallas.append(f"falta {rel}")
            continue
        with open(path, encoding="utf-8") as fh:
            payload = json.load(fh)
        for k in claves:
            if k not in payload:
                fallas.append(f"{rel}: falta la clave {k}")

    path = os.path.join(REPO, "_data", "administraciones.yml")
    if not os.path.exists(path):
        fallas.append("falta _data/administraciones.yml")
    else:
        try:
            import yaml
            with open(path, encoding="utf-8") as fh:
                data = yaml.safe_load(fh)
            for k in ("dataset", "administraciones", "junta_municipal"):
                if k not in data:
                    fallas.append(f"_data/administraciones.yml: falta {k}")
            if data.get("dataset", {}).get("contiene_gestion_actual") is not False:
                fallas.append("administraciones.yml: contiene_gestion_actual debe ser false")
            if len(data.get("administraciones", [])) != 4:
                fallas.append("administraciones.yml: se esperaban 4 administraciones")
        except Exception as exc:  # noqa: BLE001
            fallas.append(f"administraciones.yml no parsea: {exc}")

    path = os.path.join(REPO, "_data", "emergencia_cronologia.yml")
    if not os.path.exists(path):
        fallas.append("falta _data/emergencia_cronologia.yml")
    else:
        try:
            import yaml
            with open(path, encoding="utf-8") as fh:
                data = yaml.safe_load(fh)
            publicables = [h for h in data.get("hitos", []) if h.get("publicar")]
            if not publicables:
                fallas.append("cronología: no hay hitos publicables")
            for h in publicables:
                if not h.get("fuente_url"):
                    fallas.append(f"cronología: hito {h.get('fecha')} sin fuente_url")
        except Exception as exc:  # noqa: BLE001
            fallas.append(f"emergencia_cronologia.yml no parsea: {exc}")


def fallas_pagina(fallas):
    if not os.path.exists(PAGINA):
        fallas.append("falta emergencia-2026.markdown")
        return
    src = leer(PAGINA)

    fm = re.match(r"^---\n(.*?)\n---", src, re.S)
    if not fm:
        fallas.append("la página no tiene frontmatter")
    else:
        front = fm.group(1)
        if "last_modified_at:" not in front:
            fallas.append("falta last_modified_at en el frontmatter")
        if "permalink: /emergencia-2026/" not in front:
            fallas.append("falta permalink /emergencia-2026/")

    # La fecha de corte se suministra vía Liquid; se controla en el HTML.
    if ".fecha_corte" not in src and "11/09/2026" not in src:
        fallas.append("la página no declara la fecha de corte del registro")

    bajo = src.lower()
    for frase in PROMESAS:
        if frase in bajo:
            fallas.append(f"promesa de trámite futuro: «{frase}»")

    # La lista negra se evalúa fuera de las citas entre guillemets: citar una
    # fórmula para explicar por qué se descartó no es usarla.
    sin_citas = re.sub(r"«[^»]*»", "", bajo)
    for palabra in LISTA_NEGRA:
        if palabra in sin_citas:
            fallas.append(f"adjetivo prohibido sobre personas: «{palabra}»")

    # Cifras de arbolado hardcodeadas: se admite el número solo en frontmatter
    # (título/descripción) o dentro de un bloque Liquid.
    cuerpo = re.sub(r"\{%.*?%\}", "", src, flags=re.S)
    cuerpo = re.sub(r"\{\{.*?\}\}", "", cuerpo, flags=re.S)
    cuerpo = re.sub(r"^---.*?---", "", cuerpo, count=1, flags=re.S)
    for cifra in CIFRAS_PROHIBIDAS:
        if cifra in cuerpo:
            fallas.append(f"cifra hardcodeada en el Markdown: {cifra}")

    # Fallecidos: si aparece la palabra, la fuente tiene que estar cerca.
    for m in re.finditer(r"fallecid", bajo):
        ventana = bajo[max(0, m.start() - 450): m.end() + 450]
        if not any(f in ventana for f in ("abc", "política online", "politica online", "dw", "fuente")):
            fallas.append("cifra de fallecidos sin fuente identificable cerca")


def fallas_html(fallas):
    if not os.path.exists(SITIO):
        fallas.append("no se generó _site/emergencia-2026/index.html (correr jekyll build)")
        return
    html_src = leer(SITIO)
    texto = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html_src))

    if len(html_src.encode("utf-8")) > 60_000:
        fallas.append("la página supera los 60 KB de HTML")

    for rotulo in ("1.982", "750", "51,2", "sin datos", "hasta el 11/09/2026"):
        if rotulo not in texto:
            fallas.append(f"el HTML no muestra «{rotulo}»: ¿Liquid sin datos?")

    # La tasa vieja (86/1.982 = 4,3 %) se retiró: 2024 no está cubierto.
    # Se permite citarla entre guillemets en el registro de correcciones.
    sin_citas = re.sub(r"«[^»]*»", "", texto)
    if "4,3" in sin_citas:
        fallas.append("el HTML todavía muestra la tasa vieja 4,3")

    if "{{" in html_src or "{%" in html_src:
        fallas.append("quedaron etiquetas Liquid sin renderizar en el HTML")


def revisar_urls(fallas):
    vistos = set()
    fuentes = [PAGINA, TAXO,
               os.path.join(REPO, "_data", "emergencia_cronologia.yml"),
               os.path.join(REPO, "_data", "administraciones.yml")]
    for path in fuentes:
        if not os.path.exists(path):
            continue
        for url in re.findall(r'https?://[^\s"\'<>)]+', leer(path)):
            url = url.rstrip(".,;")
            if url in vistos:
                continue
            vistos.add(url)
            if "github.com/miravosqueinteresante/datos-publicos" in url:
                continue
            req = urllib.request.Request(url, method="HEAD",
                                         headers={"User-Agent": "municipalidad-check/1.0"})
            try:
                with urllib.request.urlopen(req, timeout=12) as resp:
                    code = resp.status
                if code in (404, 410):
                    fallas.append(f"URL rota ({code}): {url}")
            except urllib.error.HTTPError as exc:
                if exc.code in (404, 410):
                    fallas.append(f"URL rota ({exc.code}): {url}")
                elif exc.code not in ALLOW_HTTP:
                    print(f"  aviso: {url} -> HTTP {exc.code}")
            except Exception as exc:  # noqa: BLE001
                print(f"  aviso: {url} no verificable ({exc.__class__.__name__})")
    print(f"  URLs revisadas: {len(vistos)}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sin-red", action="store_true", help="no verifica URLs externas")
    args = parser.parse_args()

    fallas: list[str] = []
    print("== DATOS ==")
    fallas_datos(fallas)
    print("== MARKDOWN ==")
    fallas_pagina(fallas)
    print("== HTML GENERADO ==")
    fallas_html(fallas)
    if not args.sin_red:
        print("== URLs ==")
        revisar_urls(fallas)

    print("\n== RESULTADO ==")
    if fallas:
        for f in fallas:
            print(f"FALLA: {f}")
        return 1
    print("OK: datos, página y HTML pasan los controles.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
