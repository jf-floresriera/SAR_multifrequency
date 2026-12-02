# -*- coding: utf-8 -*-
"""
ZENODO: BORRADOR DEL CONJUNTO DE DATOS DEL ARTÍCULO / Zenodo: draft dataset record for the article
==================================================================================================
Comprime desde Drive lo que produce ESTE trabajo y lo sube a un BORRADOR de Zenodo con su metadatos. NO publica: el autor revisa
el borrador en la web y pulsa «Publish» (publicar asigna el DOI y ya no se pueden cambiar los archivos, solo crear versiones nuevas).

Se sube (≈ 6 GB, bajo el límite de Zenodo de 50 GB y 100 archivos por registro):
  1. GUAIRA-SAR_InSAR_productos.zip   02_procesados/ (nisar, nisar_pre, sentinel1, sentinel1_pre, mosaicos, descomposicion, metricas_insar)
  2. GUAIRA-SAR_resultados_tablas.zip 03_resultados/ + 05_documentacion/tablas + alineacion_manual_local.json + pasos_ejecutados.csv + logs/
  3. GUAIRA-SAR_articulo.zip          06_articulo/ SIN los archivos con imágenes Vantor (Fig. 9, Figs. S8–S9, Word)
NO se sube: datos crudos (públicos en ASF, Umbra, HOTOSM, Copernicus EMS; se citan en Datos y recursos), productos de UCSD (son de
UCSD), recortes y figuras con Vantor/Planet (CC BY-NC 4.0) ni 02_procesados/recortes_zonas.

Necesita un token personal de Zenodo (Applications → Personal access tokens, permisos deposit:write y deposit:actions) guardado en
Secretos de Colab como ZENODO_TOKEN (o ZENODO_SANDBOX_TOKEN para la prueba en sandbox.zenodo.org).
Variables: SANDBOX (True = prueba en sandbox.zenodo.org, por defecto), DEPOSITO_ID (None = crear uno nuevo; un id = agregar a ese borrador).
The code itself is archived separately through the GitHub–Zenodo integration (a GitHub release creates its own DOI).
"""
import glob
import json
import os
import zipfile

import requests

RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
SANDBOX = bool(globals().get("SANDBOX", True))
DEPOSITO_ID = globals().get("DEPOSITO_ID", None)
TMP = globals().get("TMP_ZENODO", "/content/zenodo_tmp")
URL = "https://sandbox.zenodo.org/api" if SANDBOX else "https://zenodo.org/api"


def _token():
    nombre = "ZENODO_SANDBOX_TOKEN" if SANDBOX else "ZENODO_TOKEN"
    try:
        from google.colab import userdata
        return userdata.get(nombre)
    except Exception:
        t = os.environ.get(nombre)
        if not t:
            raise SystemExit(f"Falta el token {nombre} (Secretos de Colab o variable de entorno) / missing token {nombre}")
        return t


CON_VANTOR = ("Fig09_", "FigS8_", "FigS9_", ".docx")                 # contienen imágenes Vantor CC BY-NC / contain Vantor imagery
PAQUETES = {
    "GUAIRA-SAR_InSAR_productos.zip": [f"{RAIZ}/02_procesados/{d}" for d in
                                       ("nisar", "nisar_pre", "sentinel1", "sentinel1_pre", "mosaicos", "descomposicion", "metricas_insar")],
    "GUAIRA-SAR_resultados_tablas.zip": [f"{RAIZ}/03_resultados", f"{RAIZ}/05_documentacion/tablas", f"{RAIZ}/05_documentacion/logs",
                                         f"{RAIZ}/05_documentacion/alineacion_manual_local.json",
                                         f"{RAIZ}/05_documentacion/pasos_ejecutados.csv"],
    "GUAIRA-SAR_articulo.zip": [f"{RAIZ}/06_articulo"],
}


def _zip(nombre, rutas):
    os.makedirs(TMP, exist_ok=True)
    out = os.path.join(TMP, nombre)
    n = 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, allowZip64=True) as z:
        for r in rutas:
            fs = [r] if os.path.isfile(r) else glob.glob(f"{r}/**/*", recursive=True)
            for f in fs:
                b = os.path.basename(f)
                if not os.path.isfile(f) or b == "desktop.ini" or b.endswith(".gpic"):
                    continue
                if any(b.startswith(c) or b.endswith(c) for c in CON_VANTOR):
                    continue
                z.write(f, os.path.relpath(f, os.path.dirname(RAIZ)))
                n += 1
    print(f"   {nombre}: {n} archivos / files · {os.path.getsize(out) / 1e9:.2f} GB", flush=True)
    return out


METADATOS = {
    "upload_type": "dataset",
    "title": "GUAIRA-SAR: multi-frequency InSAR (C- and L-band) products, X-band building indices and article package for the "
             "24 June 2026 Venezuela earthquake doublet (La Guaira coast)",
    "creators": [{"name": "Flores Riera, Jesús Enrique", "affiliation": "Universidad Nacional de Colombia"}],
    "description": (
        "<p>Products and results of the article <i>From fault to façade: multi-frequency SAR (C-, L- and X-band) and high-resolution "
        "optical observations of the 24 June 2026 Venezuela earthquake doublet along the La Guaira coast</i> (submitted to "
        "Seismological Research Letters).</p>"
        "<ul><li><b>GUAIRA-SAR_InSAR_productos.zip</b>: line-of-sight displacement (mm, positive toward the satellite) and coherence "
        "GeoTIFFs of Sentinel-1 (C-band, ASF HyP3 INSAR_GAMMA) and NISAR (L-band, GUNW with split-spectrum ionospheric correction), "
        "coseismic and pre-event pairs; mosaics; East/Up decomposition; comparison metrics.</li>"
        "<li><b>GUAIRA-SAR_resultados_tablas.zip</b>: per-building coherence loss and X-band indices, damage–deformation variables, "
        "all tables (ES/EN), Umbra–optical co-registration offsets and processing logs.</li>"
        "<li><b>GUAIRA-SAR_articulo.zip</b>: final figures (ES/EN; pdf, eps, tiff, png), tables and supplement, except figures with "
        "Vantor imagery (CC BY-NC 4.0), which are reproduced by the notebook from the Vantor open-data bucket.</li></ul>"
        "<p>Raw data are not redistributed; they are openly available from ASF (Sentinel-1, NISAR), the Umbra Open Data Program, "
        "HOTOSM and Copernicus EMS (EMSR884). Code and notebook: https://github.com/jf-floresriera/SAR_multifrequency "
        "(see docs/REPRODUCE.md).</p>"),
    "access_right": "open",
    "license": "cc-by-4.0",
    "keywords": ["InSAR", "Sentinel-1", "NISAR", "Umbra", "X-band", "earthquake damage", "coherence", "Venezuela 2026", "La Guaira"],
    "related_identifiers": [{"identifier": "https://github.com/jf-floresriera/SAR_multifrequency", "relation": "isSupplementedBy",
                             "resource_type": "software"}],
    "language": "eng",
}

if __name__ == "__main__":                                         # %run -i del cuaderno también usa __main__
    tok = _token()
    H = {"Authorization": f"Bearer {tok}"}
    print(f"Zenodo {'SANDBOX (prueba / test)' if SANDBOX else 'REAL'} · {URL}")
    if DEPOSITO_ID:
        r = requests.get(f"{URL}/deposit/depositions/{DEPOSITO_ID}", headers=H, timeout=60)
    else:
        r = requests.post(f"{URL}/deposit/depositions", headers=H, json={}, timeout=60)
    r.raise_for_status()
    dep = r.json()
    print(f"Borrador / draft id: {dep['id']}")
    print("1) Comprimiendo desde Drive / zipping from Drive …", flush=True)
    for nombre, rutas in PAQUETES.items():
        f = _zip(nombre, rutas)
        print(f"2) Subiendo / uploading {nombre} …", flush=True)
        with open(f, "rb") as fh:
            u = requests.put(f"{dep['links']['bucket']}/{nombre}", data=fh, headers=H, timeout=None)
        u.raise_for_status()
        os.remove(f)
        print(f"   ✅ {nombre} ({u.json().get('size', 0) / 1e9:.2f} GB)")
    m = requests.put(f"{URL}/deposit/depositions/{dep['id']}", headers={**H, "Content-Type": "application/json"},
                     data=json.dumps({"metadata": METADATOS}), timeout=60)
    m.raise_for_status()
    web = dep["links"].get("html", f"{URL.replace('/api', '')}/deposit/{dep['id']}")
    print(f"\n✅ Borrador listo / draft ready: {web}")
    print("   NO está publicado. Revíselo en la web (autores, ORCID, descripción) y pulse «Publish» para obtener el DOI.")
    print("   NOT published. Review it on the web (authors, ORCID, description) and press «Publish» to get the DOI.")
