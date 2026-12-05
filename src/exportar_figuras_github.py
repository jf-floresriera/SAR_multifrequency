# -*- coding: utf-8 -*-
"""
Figuras del artículo para la galería del repositorio / Article figures for the repository gallery
=================================================================================================
Toma las figuras finales de 06_articulo (paso `paquete`) y escribe versiones JPEG reducidas (≤ 1800 px) en
<InSAR_LaGuaira_Resultados>/para_github/docs/img/articulo/, más un ZIP con todas, para copiarlas a docs/img/articulo.
No exporta imágenes ópticas con licencia CC BY-NC (Vantor, Planet) ni mapas base de Esri: la Fig. 9 del artículo
(con Vantor) se sustituye en la galería por la Fig. S10 (índices de banda X por edificio).
Takes the final figures from 06_articulo and writes reduced JPEGs plus a ZIP; no CC BY-NC optical imagery is exported.
"""
import os
import zipfile

from PIL import Image

Image.MAX_IMAGE_PIXELS = None
RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
ART = f"{RAIZ}/06_articulo"
BASE = os.path.dirname(RAIZ)
OUT = f"{BASE}/para_github/docs/img/articulo"
os.makedirs(OUT, exist_ok=True)

FIGURAS = [   # (archivo en 06_articulo sin _idioma.png, nombre en GitHub sin _idioma.jpg)
    ("figuras/Fig01_ubicacion", "fig01_ubicacion"),
    ("figuras/Fig02_datos_cobertura", "fig02_datos_cobertura"),
    ("figuras/Fig03_flujo_trabajo", "fig03_flujo_trabajo"),
    ("figuras/Fig04_LOS_C_vs_L", "fig04_los_C_vs_L"),
    ("figuras/Fig05_perfil", "fig05_perfil"),
    ("figuras/Fig06_este_vertical", "fig06_este_vertical"),
    ("figuras/Fig07_coherencia_cobertura", "fig07_coherencia_cobertura"),
    ("figuras/Fig08_perdida_coherencia", "fig08_perdida_coherencia"),
    ("suplementario/FigS10_indices_X_completos", "fig09_indices_banda_x"),   # sin Vantor / no Vantor imagery
    ("figuras/Fig10_danio_deformacion", "fig10_danio_deformacion"),
]

hechos = []
for origen, destino in FIGURAS:
    for idioma in ("es", "en"):
        f = f"{ART}/{origen}_{idioma}.png"
        if not os.path.exists(f):
            print("[–] no encontrado / not found:", f); continue
        im = Image.open(f).convert("RGB"); im.thumbnail((1800, 1800))
        sal = f"{OUT}/{destino}_{idioma}.jpg"
        im.save(sal, "JPEG", quality=85, optimize=True)
        hechos.append(sal); print(f"✓ {os.path.basename(sal)} {im.size}")

zp = f"{BASE}/para_github/figuras_github.zip"
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
    for s in hechos:
        z.write(s, os.path.basename(s))
print(f"\n{len(hechos)} figuras / figures → {OUT}\nZIP: {zp}")
