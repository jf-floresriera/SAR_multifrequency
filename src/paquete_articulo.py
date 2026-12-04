# -*- coding: utf-8 -*-
"""
PAQUETE DEL ARTÍCULO: FIGURAS DEFINITIVAS, TABLAS Y MATERIAL SUPLEMENTARIO / Article package: final figures, tables, supplement
=============================================================================================================================
Copia (no regenera) las salidas definitivas a una sola carpeta con la numeración del manuscrito:
  <RAIZ>/06_articulo/
      figuras/        Fig01…Fig10  (es/en · png, pdf, tiff, eps)
      tablas/         Tabla1…Tabla3 (es/en · csv, md)
      suplementario/  FigS1…FigS11 y TablaS1…TablaS11
      INDICE_es.md / INDEX_en.md   (qué es cada archivo y de dónde sale)
Correr al final (después de E1/E2). Si falta una fuente, la lista como FALTA y sigue.
Copies (does not regenerate) the final outputs into one folder numbered as in the manuscript; run last.
"""
import os
import shutil

RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
FIG, DOC, RES = f"{RAIZ}/04_figuras", f"{RAIZ}/05_documentacion", f"{RAIZ}/03_resultados"
OUT = f"{RAIZ}/06_articulo"
import glob as _glob
for _viejo in ("Fig05_este_vertical", "Fig06_perfil"):   # nombres anteriores (04-dic-2026: el perfil pasó a Fig. 5 por el orden de citas)
    for _f in _glob.glob(f"{OUT}/figuras/{_viejo}_*"):
        os.remove(_f)
EXT_FIG = ("png", "pdf", "tiff", "eps")

# (nombre destino, ruta fuente sin _idioma.ext, descripción es, descripción en)
FIGURAS = [
    ("Fig01_ubicacion",            f"{FIG}/borradores/mapa_ubicacion",          "Ubicación, fallas activas (GEM) y epicentros (USGS)", "Location, active faults (GEM) and epicentres (USGS)"),
    ("Fig02_datos_cobertura",      f"{FIG}/borradores/fig_cobertura",           "Huellas de los datos y geometrías de vuelo/mirada", "Data footprints and flight/look geometries"),
    ("Fig03_flujo_trabajo",        f"{FIG}/borradores/flujo_metodologia",       "Flujo de trabajo por pregunta (docs/hacer_flujo_carriles.py)", "Workflow by research question (docs/hacer_flujo_carriles.py)"),
    ("Fig04_LOS_C_vs_L",           f"{FIG}/borradores/comparacion_modelos",     "Desplazamiento LOS C vs L (±400 mm)", "LOS displacement C vs L (±400 mm)"),
    ("Fig05_perfil",               f"{FIG}/borradores/insar_perfil_comparable", "Perfil N–S a 66,95° O (se cita antes que la descomposición)", "N–S profile at 66.95° W (cited before the decomposition)"),
    ("Fig06_este_vertical",        f"{FIG}/borradores/descomposicion_C_vs_L",   "Componentes Este y Vertical, C vs L", "East and Up components, C vs L"),
    ("Fig07_coherencia_cobertura", f"{FIG}/fig7_coherencia_cobertura",          "Coherencia por banda y cobertura del suelo", "Coherence by band and land cover"),
    ("Fig08_perdida_coherencia",   f"{FIG}/fig8_dcoh_C_vs_L",                   "Pérdida de coherencia ΔCOH y daño, C vs L", "Coherence loss ΔCOH and damage, C vs L"),
    ("Fig09_banda_X_compuesta",    f"{FIG}/fig9_banda_x_compuesta",            "Óptico antes/después y Umbra co-registrado (S2, S1) + índices X que más separan", "Pre/post optical and co-registered Umbra (S2, S1) + most separating X indices"),
    ("Fig10_danio_deformacion",    f"{FIG}/fig10_danio_deformacion",            "Daño vs deformación y distancia a la falla", "Damage vs deformation and fault distance"),
]
FIGURAS_S = [
    ("FigS1_UCSD_LOS_region",       f"{FIG}/suplemento/insar_comparable_ucsd_region",   "LOS de los 7 productos de UCSD (región)", "LOS of the 7 UCSD products (region)"),
    ("FigS2_UCSD_LOS_costa",        f"{FIG}/suplemento/insar_comparable_ucsd_costa",    "LOS de los 7 productos de UCSD (costa)", "LOS of the 7 UCSD products (coast)"),
    ("FigS3_franjas_con_UCSD",       f"{FIG}/suplemento/comparacion_franjas_con_ucsd",   "Franjas incluyendo ALOS-2/NISAR de UCSD", "Fringes including UCSD ALOS-2/NISAR"),
    ("FigS4_LOS_con_UCSD",           f"{FIG}/suplemento/comparacion_modelos_con_ucsd",   "Desplazamiento LOS incluyendo UCSD", "LOS displacement including UCSD"),
    ("FigS5_perfil_con_UCSD",        f"{FIG}/suplemento/insar_perfil_comparable_con_ucsd", "Perfil N–S incluyendo UCSD", "N–S profile including UCSD"),
    ("FigS6_mosaico_NISAR",          f"{FIG}/borradores/mosaico_nisar",                  "Mosaicos NISAR tras el recorte del borde de 162A", "NISAR mosaics after trimming the 162A edge"),
    ("FigS7_cronologia_adquisiciones", f"{FIG}/borradores/fig_inventario",               "Cronología de adquisiciones y pares usados", "Acquisition timeline and pairs used"),
    ("FigS8_ventanas_X_crudo",       f"{FIG}/suplemento/lamina_zonas_crudo",             "Ventanas S1–S5: óptico pre/post y Umbra co-registrado", "Windows S1–S5: pre/post optical and co-registered Umbra"),
    ("FigS10_indices_X_completos",   f"{FIG}/suplemento/fig_indices_banda_x_completo",   "Los 8 índices X (4 por escena) por clase de daño", "All X indices (4 per scene) by damage class"),
    ("FigS9_ventanas_X_clases",      f"{FIG}/suplemento/lamina_zonas_clasificacion",     "Ventanas S1–S5 con la clase de daño por edificio", "Windows S1–S5 with building damage class"),
    ("FigS11_troposfera_fase_altura", f"{FIG}/suplemento/troposfera_fase_altura",        "Prueba de la regresión fase–altura (no adoptada)", "Phase–elevation regression test (not adopted)"),
]
TABLAS = [
    ("Tabla1_datos",            f"{DOC}/tablas/Tabla1_datos",            "Datos SAR y ópticos", "SAR and optical data"),
    ("Tabla2_procesamiento",    f"{DOC}/tablas/Tabla2_procesamiento",    "Parámetros de procesamiento", "Processing parameters"),
    ("Tabla3_deteccion_danio",  f"{DOC}/tablas/Tabla3_deteccion_danio",  "Detección de daño por banda", "Damage detection by band"),
]
TABLAS_S = [
    ("TablaS1_calidad",              f"{DOC}/tablas/TablaS1_calidad",                      "Calidad por producto", "Per-product quality"),
    ("TablaS2_mosaicos",             f"{DOC}/tablas/TablaS2_mosaicos",                     "Costuras de los mosaicos", "Mosaic seams"),
    ("TablaS3_comparaciones",        f"{DOC}/tablas/TablaS3_comparaciones",                "Comparaciones C vs L y propios vs UCSD", "C vs L and own vs UCSD comparisons"),
    ("TablaS4_dcoh_por_pasada",      f"{RES}/coherencia/tabla4_dcoh",                      "ΔCOH por pasada y clase de daño", "ΔCOH per track and damage class"),
    ("TablaS5_indices_X_completos",  f"{RES}/banda_x/tabla3_banda_x",                      "Todos los índices X (alineado y sin alinear)", "All X indices (aligned and unaligned)"),
    ("TablaS6_coregistro_X",         f"{RES}/banda_x/registro_alineacion",                 "Desfases y calidad del co-registro Umbra–óptico", "Umbra–optical offsets and co-registration quality"),
    ("TablaS7_sensibilidad_X",       f"{RES}/banda_x/sensibilidad_alineacion",             "Sensibilidad de δ al co-registro", "Sensitivity of δ to co-registration"),
    ("TablaS8_danio_por_distancia",  f"{RES}/danio_deformacion/tabla_clases",              "Distancia a la falla y gradientes LOS por clase de daño", "Fault distance and LOS gradients by damage class"),
    ("TablaS9_regresion_logistica",  f"{RES}/danio_deformacion/tabla_logistica",           "Regresiones logísticas y AUC espacial", "Logistic regressions and spatial AUC"),
    ("TablaS10_troposfera_productos", f"{RAIZ}/02_procesados/troposfera/tabla_troposfera_productos", "Troposfera por producto: sin corrección, fase–altura y GACOS", "Troposphere per product: none, phase–elevation and GACOS"),
    ("TablaS11_troposfera_C_vs_L",   f"{RAIZ}/02_procesados/troposfera/tabla_troposfera_C_vs_L", "Acuerdo C vs L con cada corrección troposférica", "C vs L agreement with each tropospheric correction"),
]


def _copiar(dest_dir, nombre, fuente, exts, idiomas=("es", "en")):
    """Copia fuente_{es,en}.ext; si no hay versión por idioma, copia fuente.ext. Devuelve lista de faltantes."""
    os.makedirs(dest_dir, exist_ok=True)
    faltan, hechos = [], 0
    for ext in exts:
        sin_idioma = f"{fuente}.{ext}"
        if os.path.exists(sin_idioma) and not any(os.path.exists(f"{fuente}_{i}.{ext}") for i in idiomas):
            shutil.copy2(sin_idioma, f"{dest_dir}/{nombre}.{ext}"); hechos += 1; continue
        for i in idiomas:
            src = f"{fuente}_{i}.{ext}"
            if os.path.exists(src):
                shutil.copy2(src, f"{dest_dir}/{nombre}_{i}.{ext}"); hechos += 1
            elif ext in ("png", "csv"):
                faltan.append(os.path.relpath(src, RAIZ))
    return faltan, hechos


faltantes, filas_idx = [], []
for carpeta, lista, exts in (("figuras", FIGURAS, EXT_FIG), ("tablas", TABLAS, ("csv", "md")),
                             ("suplementario", FIGURAS_S, EXT_FIG), ("suplementario", TABLAS_S, ("csv", "md"))):
    for nombre, fuente, es, en in lista:
        f, n = _copiar(f"{OUT}/{carpeta}", nombre, fuente, exts)
        faltantes += f
        filas_idx.append((carpeta, nombre, es, en, os.path.relpath(fuente, RAIZ), n))
        print(("✅" if n else "❌"), f"{carpeta}/{nombre}  ({n} archivos)")

for idi, tit, cab in (("es", "INDICE_es.md", "| Carpeta | Archivo | Contenido | Fuente | Archivos |"),
                      ("en", "INDEX_en.md", "| Folder | File | Content | Source | Files |")):
    with open(f"{OUT}/{tit}", "w", encoding="utf-8") as fh:
        fh.write("# Paquete del artículo SRL — GUAIRA-SAR\n\n" if idi == "es" else "# SRL article package — GUAIRA-SAR\n\n")
        fh.write("Generado por `src/paquete_articulo.py` (paso `paquete`). Numeración = manuscrito.\n\n" if idi == "es"
                 else "Generated by `src/paquete_articulo.py` (step `paquete`). Numbering = manuscript.\n\n")
        fh.write(cab + "\n|---|---|---|---|---|\n")
        for carpeta, nombre, es, en, src, n in filas_idx:
            fh.write(f"| {carpeta} | {nombre} | {es if idi == 'es' else en} | `{src}` | {n} |\n")
        if idi == "es":
            fh.write("\nLas láminas S8–S9 contienen imágenes Vantor (CC BY-NC 4.0): no subir a repositorios públicos.\n")
        else:
            fh.write("\nPlates S8–S9 contain Vantor imagery (CC BY-NC 4.0): do not upload to public repositories.\n")

print(f"\n📁 {OUT}")
print("FALTA / missing:" if faltantes else "Todo completo / all present.", *faltantes, sep="\n  ")
