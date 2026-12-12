#!/usr/bin/env python3
"""Sincroniza los JSON agregados de MuchoTexto Data al sitio Jekyll.

Descarga `reclamos.json` y `arbolado.json` desde
https://github.com/miravosqueinteresante/datos-publicos y los escribe en
`_data/` para que el sitio los consuma vía `site.data.*`.

Seguridad: si la descarga falla, NO se rompe el build. Se conserva el snapshot
commiteado; si no hay snapshot y se pasó `--local-src`, se copia desde un
checkout local del repo de datos. Siempre sale 0.

Uso:
    python scripts/sync_datos.py
    python scripts/sync_datos.py --local-src "../Datos Publicos/www/datos"
    python scripts/sync_datos.py --local-only
"""

import argparse
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BASE_URL = ("https://raw.githubusercontent.com/miravosqueinteresante/"
            "datos-publicos/main/www/datos/")
TIMEOUT = 60

# archivo -> claves mínimas que debe tener para considerarse válido
FILES = {
    "reclamos.json": ("_meta", "kpis", "por_anio", "por_categoria", "por_dependencia"),
    "arbolado.json": ("_meta", "grupos", "titular", "administraciones"),
    "emergencia.json": ("_meta", "espera", "cierre", "cobertura_finalizados"),
}


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "municipalidad-sync/1.0"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        return json.loads(resp.read().decode("utf-8"))


def valid(payload, required):
    if not isinstance(payload, dict):
        return False
    return all(k in payload for k in required)


def describe(payload):
    if "kpis" in payload:
        return "%d registros" % payload["kpis"].get("total", 0)
    if "espera" in payload:
        return "%d pendientes con fecha" % payload["espera"]["global"].get("n", 0)
    return "%d registros de arbolado" % payload.get("total_registros_arbolado", 0)


def sync_file(name, required, local_src):
    out_path = os.path.join(REPO_DIR, "_data", name)

    if local_src:
        src = os.path.join(local_src, name)
        if not os.path.exists(src):
            print("  WARN: no existe %s; se conserva el snapshot." % src)
            return 0
        with open(src, "r", encoding="utf-8") as f:
            payload = json.load(f)
        if not valid(payload, required):
            print("  WARN: %s local inválido; se conserva el snapshot." % name)
            return 0
        origen = "local"
    else:
        try:
            payload = fetch_json(BASE_URL + name)
            if not valid(payload, required):
                raise ValueError("estructura inválida")
            origen = "red"
        except Exception as exc:
            print("  WARN: sync de %s fallido (%s). Se conserva el snapshot local." % (name, exc))
            return 0

    payload.setdefault("_meta", {})["sincronizado"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print("OK: _data/%s = %s (%s)" % (name, describe(payload), origen))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local-only", action="store_true",
                        help="no toca la red; informa el snapshot actual")
    parser.add_argument("--local-src", default=None,
                        help="carpeta con los JSON de respaldo (p. ej. ../Datos Publicos/www/datos)")
    args = parser.parse_args()

    if args.local_only:
        for name in FILES:
            path = os.path.join(REPO_DIR, "_data", name)
            if not os.path.exists(path):
                print("%s: no existe" % name)
                continue
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            print("%s: %s (sync %s)" % (
                name, describe(data), data.get("_meta", {}).get("sincronizado", "?")))
        return 0

    for name, required in FILES.items():
        sync_file(name, required, args.local_src)
    return 0


if __name__ == "__main__":
    sys.exit(main())
