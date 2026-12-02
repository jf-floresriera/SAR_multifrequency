# -*- coding: utf-8 -*-
"""
BANDA X FINAL EN COLAB = MISMO PROCESO QUE EN LA PC / X-band final products in Colab = same process as on the PC
==================================================================================================================
Corre en Colab EXACTAMENTE los mismos scripts que se usaron en la PC (no otro código):
  1) `alinear_local.py descargar_alta <ZONA> --lado <L>`: recorte 0,35 m/píxel de Vantor 21-mar, Vantor 29-jun, Umbra 30-jun (48° izq.)
     y Umbra 2-jul (27° der.) alrededor de cada zona (bloques con reintentos + reproyección bilineal a UTM 19N).
  2) `estadisticas_local.py`: calidad del co-registro, índices de banda X por edificio (Lee, CV, GLCM…), Kruskal–Wallis + ε² +
     Holm, δ de Cliff (IC 95 %) y AUC, sensibilidad a la alineación, y las láminas (crudo y clasificación).
Entradas: 05_documentacion/alineacion_manual_local.json (zonas, desfases ΔE/ΔN y tamaño `lado_m`, hechos en la PC; ver
docs/ALINEACION_LOCAL.md) y 01_datos_crudos/danio_referencia/danio_referencia.gpkg.
Salidas (Drive):
  04_figuras/fig9_indices_banda_x_{es,en}.{pdf,eps,tiff,png}                 ← Fig. 9
  04_figuras/suplemento/lamina_zonas_{crudo,clasificacion}_{es,en}.{pdf,eps,tiff,png}
  03_resultados/banda_x/tabla3_banda_x_{es,en}.csv · registro_alineacion_{es,en}.csv · indices_edificios.csv · sensibilidad_alineacion.csv
Trabajo intermedio: <TRABAJO>/guaira_local (recortes; Vantor CC BY-NC → no subir a GitHub).
"""
import json
import os
import shutil
import subprocess
import sys

RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
TRAB = globals().get("TRABAJO", os.path.join(os.path.dirname(RAIZ), "inventario_2026"))
SRC_ = globals().get("SRC", os.path.dirname(os.path.abspath(globals().get("__file__", "."))))
CAR = os.path.join(TRAB, "guaira_local")
BOOT = int(globals().get("N_BOOT", 2000))
os.makedirs(CAR, exist_ok=True)


def _correr(args):
    """Corre un script del repositorio como en la PC y muestra su salida línea a línea."""
    print("$ python " + " ".join(os.path.basename(a) if a.endswith(".py") else a for a in args), flush=True)
    p = subprocess.Popen([sys.executable, "-u", *args], cwd=SRC_, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                         encoding="utf-8", errors="replace", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    for linea in p.stdout:
        linea = linea.rstrip()
        if linea and not ("%  ·" in linea or "Warning" in linea or "PostScript" in linea or "warnings.warn" in linea):
            print("   " + linea.split("\r")[-1], flush=True)
    if p.wait() != 0:
        raise RuntimeError(f"falló / failed: {' '.join(args)}")


# 1) zonas y alineación hechas en la PC → carpeta de trabajo
# Copia del repositorio (config/) si el Drive no la tiene: así se reproduce sin la PC del autor
# repository copy (config/) if Drive lacks it: reproducible without the author's PC
_alin_drive = f"{RAIZ}/05_documentacion/alineacion_manual_local.json"
if not os.path.exists(_alin_drive):
    os.makedirs(os.path.dirname(_alin_drive), exist_ok=True)
    shutil.copy(os.path.join(SRC_, "..", "config", "alineacion_manual_local.json"), _alin_drive)
    print("Alineación tomada del repositorio / alignment taken from the repository: config/alineacion_manual_local.json")
alin = json.load(open(_alin_drive, encoding="utf-8"))
shutil.copy(_alin_drive, f"{CAR}/alineacion_manual_local.json")
zonas = {}
for z, d in alin.items():
    v = next(iter(d.values()))
    zonas[z] = dict(lat=v["lat"], lon=v["lon"], lado=float(v.get("lado_m", 700)))
json.dump({z: [v["lat"], v["lon"]] for z, v in zonas.items()}, open(f"{CAR}/sitios_local.json", "w"), indent=1)
print("Zonas / zones: " + " · ".join(f"{z} {v['lado']:.0f} m ({v['lat']:.5f}, {v['lon']:.5f})" for z, v in zonas.items()))

# 2) recortes en alta resolución (se omiten los ya bajados) / high-res crops (existing ones are skipped)
# misma malla que en la PC: zonas de 700 m → recorte de 1300 m; S5 (1100 m) → 1600 m (descargar_alta --lado 1000)
for z, v in zonas.items():
    lado_desc = 700.0 if v["lado"] <= 700 else (1000.0 if v["lado"] <= 1100 else v["lado"])
    _correr([os.path.join(SRC_, "alinear_local.py"), "descargar_alta", z, "--lado", str(lado_desc), "--carpeta", CAR])

# 3) estadísticas y láminas con el mismo script de la PC / same statistics and sheets script as on the PC
_correr([os.path.join(SRC_, "estadisticas_local.py"), "--carpeta", CAR, "--drive", RAIZ, "--boot", str(BOOT)])

# 4) copiar a las carpetas del artículo / copy to the paper folders
est = os.path.join(CAR, "estadisticas")
fig, sup, res = f"{RAIZ}/04_figuras", f"{RAIZ}/04_figuras/suplemento", f"{RAIZ}/03_resultados/banda_x"
for d in (fig, sup, res):
    os.makedirs(d, exist_ok=True)
copias = []
for idi in ("es", "en"):
    for ext in ("pdf", "eps", "tiff", "png"):
        for origen, destino in ((f"fig9_compuesta_{idi}.{ext}", f"{fig}/fig9_banda_x_compuesta_{idi}.{ext}"),
                                (f"fig_indices_x_local_{idi}.{ext}", f"{sup}/fig_indices_banda_x_completo_{idi}.{ext}"),
                                (f"lamina_zonas_crudo_{idi}.{ext}", f"{sup}/lamina_zonas_crudo_{idi}.{ext}"),
                                (f"lamina_zonas_clasificacion_{idi}.{ext}", f"{sup}/lamina_zonas_clasificacion_{idi}.{ext}")):
            if os.path.exists(os.path.join(est, origen)):
                shutil.copy(os.path.join(est, origen), destino); copias.append(destino)
    for origen, destino in ((f"tabla_x_kruskal_cliff_{idi}.csv", f"tabla3_banda_x_{idi}.csv"),
                            (f"registro_alineacion_{idi}.csv", f"registro_alineacion_{idi}.csv")):
        if os.path.exists(os.path.join(est, origen)):
            shutil.copy(os.path.join(est, origen), f"{res}/{destino}"); copias.append(f"{res}/{destino}")
for f_ in ("indices_edificios.csv", "sensibilidad_alineacion.csv"):
    if os.path.exists(os.path.join(est, f_)):
        shutil.copy(os.path.join(est, f_), f"{res}/{f_}"); copias.append(f"{res}/{f_}")
print(f"\n✅ {len(copias)} archivos / files → 04_figuras (Fig. 9 compuesta), 04_figuras/suplemento (láminas, 8 índices), 03_resultados/banda_x (tablas)")
for c_ in copias:
    if c_.endswith((".png", ".csv")):
        print("   " + c_.replace(RAIZ + "/", ""))
