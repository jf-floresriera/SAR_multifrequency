# -*- coding: utf-8 -*-
"""
RECORTE DEL BORDE DE PASADA EN NISAR / NISAR swath-edge trimming
=================================================================
Diagnóstico (01-dic-2026, docs/notas_procesamiento.md): en NISAR T162A F007 la franja de ~8 km junto al BORDE ESTE de la pasada
está mal desenvuelta (diferencia con UCSD −43 a −77 mm en 0–8 km del borde; ≈ 0 a más de 10 km; UCSD tampoco la cubre en un
72 %). Al unirse con T061A en el mosaico ascendente producía el escalón de ~300 mm del perfil en lat 10,47.
Corrección (criterio geométrico, independiente de UCSD): se enmascaran los píxeles a menos de BORDE_KM del borde indicado del área
válida, fila por fila, en las capas LOS (`_los_m`, `_los_iono_m`) y vectores de mirada no; la coherencia se conserva.
Se guarda el original como `<archivo>.tif.sin_recorte` (no termina en .tif, ningún script lo toma) (una sola vez) → el paso es idempotente y reversible.

Variables: RECORTES = {"T162A_F007": ("este", 10.0)}  (producto → (borde, km)); bordes: "este" / "oeste".
"""
import glob
import os
import shutil

import numpy as np

RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
RECORTES = globals().get("RECORTES", {"T162A_F007": ("este", 10.0)})
CAPAS = ("_los_m.tif", "_los_iono_m.tif")


def recortar(ruta, borde, km):
    import rasterio
    orig = ruta + ".sin_recorte"                                # no termina en .tif: ningún glob lo toma
    if not os.path.exists(orig):
        shutil.copy(ruta, orig)                                   # respaldo del original / keep the original
    with rasterio.open(orig, driver="GTiff") as s:
        a = s.read(1); perfil = s.profile; px = abs(s.res[0])
        nd = s.nodata
    v = np.isfinite(a) & (a != 0) & ((a != nd) if nd is not None else True)
    cols = np.arange(a.shape[1])
    if borde == "este":
        ref = np.array([cols[r][-1] if r.any() else -10 ** 9 for r in v]); dist = (ref[:, None] - cols[None, :]) * px / 1000
    else:
        ref = np.array([cols[r][0] if r.any() else 10 ** 9 for r in v]); dist = (cols[None, :] - ref[:, None]) * px / 1000
    quitar = v & (dist < km)
    b = a.copy()
    b[quitar] = nd if nd is not None else np.nan
    with rasterio.open(ruta, "w", **perfil) as d:
        d.write(b, 1)
    return quitar.sum(), v.sum()


for prod, (borde, km) in RECORTES.items():
    for capa in CAPAS:
        for ruta in sorted(glob.glob(f"{RAIZ}/02_procesados/nisar/NISAR_{prod}_*{capa}")):
            q, n = recortar(ruta, borde, km)
            print(f"✂️  {os.path.basename(ruta)}: borde {borde} {km:g} km → {q:,} de {n:,} píxeles enmascarados ({q / max(n, 1):.1%}); "
                  f"original en {os.path.basename(ruta)}.sin_recorte")
print("Siguiente / next: P('mosaico', forzar=True) → P('comparacion') → P('insar_metricas', forzar=True) → P('descomp', forzar=True) → P('tablas')")
