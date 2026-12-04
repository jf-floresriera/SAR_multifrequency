# -*- coding: utf-8 -*-
"""
Descarga de los resultados de GACOS a Drive / Download GACOS results to Drive
=============================================================================
GACOS (http://www.gacos.net) envía por correo un enlace a un .tar.gz que el servidor guarda solo 72 h.
Este paso baja cada enlace y deja los GeoTIFF (AAAAMMDD.ztd.tif) en 01_datos_crudos/gacos/<subcarpeta>/,
que es lo que lee el paso `gacos`. Si la subcarpeta ya tiene .tif, no descarga nada (idempotente), así que
la celda se puede volver a correr aunque los enlaces hayan caducado.
GACOS emails a .tar.gz link kept for 72 h; this step stores the GeoTIFFs where step `gacos` reads them.

Variable: ENLACES_GACOS = {"1_S1_025D": "http://...tar.gz", ...}
Solicitudes del 04-dic-2026 (región lat 10,0–11,0, lon −68,3 a −66,1; hora UTC de paso de cada órbita):
  1_S1_025D 10:16 (18/25-jun) · 2_S1_033A 22:42 (18/25-jun) · 3_N061A 09:58 (18-jun/30-jun)
  4_N162A 10:06 (13/25-jun)   · 5_N126D 22:54 (22-jun/04-jul) · 6_N054D 23:02 (17/29-jun)
"""
import os
import tarfile
import tempfile
import urllib.request

RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
ENLACES = globals().get("ENLACES_GACOS") or {}
BASE = f"{RAIZ}/01_datos_crudos/gacos"

if not ENLACES:
    print("⚠️ ENLACES_GACOS vacío: nada que descargar / nothing to download")

for carpeta, url in ENLACES.items():
    dest = f"{BASE}/{carpeta}"
    if os.path.isdir(dest) and any(f.endswith(".tif") for f in os.listdir(dest)):
        print(f"✔ {carpeta}: ya en Drive / already in Drive → {sorted(os.listdir(dest))}")
        continue
    if not url:
        print(f"⏳ {carpeta}: falta el enlace / missing link")
        continue
    os.makedirs(dest, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        tgz = os.path.join(tmp, "gacos.tar.gz")
        try:
            urllib.request.urlretrieve(url, tgz)
        except Exception as e:  # enlace caducado (72 h) u otro error / expired link or other error
            print(f"❌ {carpeta}: no se pudo bajar / download failed ({e}). ¿Caducó? Repita la solicitud en gacos.net")
            continue
        with tarfile.open(tgz) as t:
            for m in t.getmembers():
                if m.isfile():
                    m.name = os.path.basename(m.name)  # sin subcarpetas ni rutas / no subfolders or paths
                    t.extract(m, dest, **({"filter": "data"} if hasattr(tarfile, "data_filter") else {}))
    print(f"✅ {carpeta}: {sorted(os.listdir(dest))}")
