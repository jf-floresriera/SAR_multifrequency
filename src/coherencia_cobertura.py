# -*- coding: utf-8 -*-
"""
COHERENCIA POR BANDA Y COBERTURA DEL SUELO — Fig. 7 / Coherence by band and land cover
=======================================================================================
Coherencia co-sísmica COMPLETA (sin máscara) de banda C (Sentinel-1 ASC y DESC) y banda L (NISAR 162A, 061A, 126D, 054D) por clase de
ESA WorldCover 10 m v200 (2021; Zanaga et al., 2022), leída por internet y llevada a la grilla de los mosaicos (moda).
Estadística: mediana y fracción de píxeles con coherencia ≥ 0,3 por clase y banda; δ de Cliff L vs C por clase (IC 95 %);
Kruskal–Wallis entre clases dentro de cada banda.
Salidas: 04_figuras/fig7_coherencia_cobertura_{es,en}.{pdf,eps,tiff,png} · 03_resultados/coherencia/coherencia_cobertura_{es,en}.csv
"""
import ast
import os
import sys as _sys

import numpy as np
import pandas as pd

_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else globals().get("SRC", "."))
RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
OUT = f"{RAIZ}/03_resultados/coherencia"; FIG = f"{RAIZ}/04_figuras"; os.makedirs(OUT, exist_ok=True)
WC = "https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N09W069_Map.tif"
N_MAX = int(globals().get("N_MAX_PIX", 20000))            # píxeles por clase y banda para δ de Cliff / pixels per class for Cliff's δ
CLASES = {10: ("Bosque", "Tree cover"), 20: ("Arbustal", "Shrubland"), 30: ("Herbazal", "Grassland"), 40: ("Cultivo", "Cropland"),
          50: ("Urbano", "Built-up"), 60: ("Suelo desnudo", "Bare / sparse")}
# Coherencia COMPLETA de cada producto (los _coh de los mosaicos solo guardan ≥ 0,3: no sirven para comparar coberturas)
MOS = {"C": ["sentinel1/S1_20260618_20260625_9346", "sentinel1/S1_20260618_20260625_0B32"],
       "L": ["nisar/NISAR_T162A_F007_20260613_20260625", "nisar/NISAR_T061A_F007_20260618_20260630",
             "nisar/NISAR_T126D_F083_20260622_20260704", "nisar/NISAR_T054D_F083_20260617_20260629"]}
COLB = {"C": "#56B4E9", "L": "#009E73"}

_src = os.path.join(os.path.dirname(os.path.abspath(globals().get("__file__", "coherencia_cobertura.py"))), "indices_banda_x.py")
_ns = {"np": np, "N_BOOT": 500}
for _n in ast.parse(open(_src, encoding="utf-8").read()).body:
    if isinstance(_n, ast.FunctionDef) and _n.name in ("cliff_delta", "magnitud"):
        exec(compile(ast.Module([_n], []), "indices_banda_x.py", "exec"), _ns)
cliff_delta = _ns["cliff_delta"]

import rasterio
from rasterio.warp import reproject, Resampling

# 1) coherencia por banda en la grilla de los mosaicos + WorldCover a la misma grilla
ref = f"{RAIZ}/02_procesados/mosaicos/S1_MOSAICO_DESC_20260618_20260625_coh.tif"     # solo como grilla común / common grid only
with rasterio.open(ref) as s:
    perfil = s.profile; tr, crs, H, W = s.transform, s.crs, s.height, s.width
wc = np.zeros((H, W), "uint8")
with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", GDAL_HTTP_MAX_RETRY=5, GDAL_HTTP_RETRY_DELAY=3):
    with rasterio.open(WC) as s:
        reproject(rasterio.band(s, 1), wc, dst_transform=tr, dst_crs=crs, resampling=Resampling.mode)
print("WorldCover en la grilla / on grid:", {CLASES[k][0]: int((wc == k).sum()) for k in CLASES})
COH = {}
for b, lst in MOS.items():
    capas = []
    for nom in lst:
        with rasterio.open(f"{RAIZ}/02_procesados/{nom}_coh.tif") as s:
            c = np.full((H, W), np.nan, "float32")
            reproject(rasterio.band(s, 1), c, dst_transform=tr, dst_crs=crs, resampling=Resampling.bilinear, dst_nodata=np.nan)
        c[~((c > 0) & (c <= 1))] = np.nan
        capas.append(c)
    COH[b] = capas                                               # todas las geometrías de la banda juntas / pooled per band

# 2) estadística por clase
rng = np.random.default_rng(0)
filas, MUESTRA = [], {}
for k, (nes, nen) in CLASES.items():
    m = wc == k
    for b in COH:
        v = np.concatenate([c[m] for c in COH[b]]); v = v[np.isfinite(v)]
        MUESTRA[(k, b)] = rng.choice(v, min(len(v), N_MAX), replace=False) if len(v) else v
        filas.append(dict(clase=nes, clase_en=nen, banda=b, n_pix=len(v), mediana=np.median(v) if len(v) else np.nan,
                          p25=np.percentile(v, 25) if len(v) else np.nan, p75=np.percentile(v, 75) if len(v) else np.nan,
                          frac_coh_ge_03=(v >= 0.3).mean() if len(v) else np.nan))
T = pd.DataFrame(filas)
dl = []
for k, (nes, nen) in CLASES.items():
    a, c_ = MUESTRA[(k, "L")], MUESTRA[(k, "C")]
    d, lo, hi = cliff_delta(a, c_) if len(a) > 5 and len(c_) > 5 else (np.nan,) * 3
    dl.append(dict(clase=nes, delta_L_vs_C=d, ic95=f"[{lo:.2f}, {hi:.2f}]"))
T = T.merge(pd.DataFrame(dl), on="clase")
from scipy.stats import kruskal
for b in COH:
    g = [MUESTRA[(k, b)] for k in CLASES if len(MUESTRA[(k, b)]) > 5]
    print(f"Kruskal–Wallis entre clases, banda {b}: H = {kruskal(*g)[0]:.0f}, p = {kruskal(*g)[1]:.1e}")
T.drop(columns="clase_en").round(4).to_csv(f"{OUT}/coherencia_cobertura_es.csv", index=False)
T.drop(columns="clase").rename(columns={"clase_en": "class", "banda": "band", "mediana": "median", "frac_coh_ge_03": "frac_coh_ge_0.3",
                                        "delta_L_vs_C": "delta_L_vs_C"}).round(4).to_csv(f"{OUT}/coherencia_cobertura_en.csv", index=False)
print(T[["clase", "banda", "n_pix", "mediana", "frac_coh_ge_03", "delta_L_vs_C", "ic95"]].round(3).to_string(index=False))

# 3) Fig. 7
import matplotlib.pyplot as plt
from estilo_figuras import aplicar_estilo, etiqueta_panel, guardar_formatos
aplicar_estilo()
orden = [k for k in CLASES if (wc == k).sum() > 500]
for idi in ("es", "en"):
    T_ = (lambda es, en: es if idi == "es" else en)
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.2), gridspec_kw=dict(width_ratios=[1.6, 1], wspace=0.28))
    fig.subplots_adjust(left=0.08, right=0.99, top=0.93, bottom=0.25)
    ax = axs[0]
    pos = np.arange(len(orden))
    for j, b in enumerate(("C", "L")):
        datos = [MUESTRA[(k, b)] for k in orden]
        bp = ax.boxplot(datos, positions=pos + (j - 0.5) * 0.36, widths=0.32, showfliers=False, patch_artist=True,
                        medianprops=dict(color="k", lw=0.9), whiskerprops=dict(lw=0.7), capprops=dict(lw=0.7))
        for p_ in bp["boxes"]:
            p_.set_facecolor(COLB[b]); p_.set_alpha(0.8); p_.set_linewidth(0.6)
    for i, k in enumerate(orden):
        d = T[(T.clase == CLASES[k][0])].delta_L_vs_C.iloc[0]
        ax.text(i, 1.01, f"δ {d:+.2f}", ha="center", va="bottom", fontsize=5.5)
    ax.axhline(0.3, color="0.4", lw=0.6, ls=":")
    ax.set_xticks(pos); ax.set_xticklabels([CLASES[k][0 if idi == "es" else 1] for k in orden], fontsize=6, rotation=20, ha="right")
    ax.set_ylim(0, 1.08); ax.set_ylabel(T_("Coherencia co-sísmica", "Co-seismic coherence"))
    fig.legend(handles=[plt.Rectangle((0, 0), 1, 1, fc=COLB[b], alpha=0.8) for b in ("C", "L")],
               labels=[T_("banda C (Sentinel-1, 7 días)", "C-band (Sentinel-1, 7 days)"), T_("banda L (NISAR, 12 días)", "L-band (NISAR, 12 days)")],
               fontsize=6.5, frameon=False, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 0.0))
    etiqueta_panel(ax, "a")
    ax = axs[1]
    for j, b in enumerate(("C", "L")):
        f_ = [T[(T.clase == CLASES[k][0]) & (T.banda == b)].frac_coh_ge_03.iloc[0] * 100 for k in orden]
        ax.barh(pos + (j - 0.5) * 0.36, f_, height=0.34, color=COLB[b], alpha=0.85)
    ax.set_yticks(pos); ax.set_yticklabels([CLASES[k][0 if idi == "es" else 1] for k in orden], fontsize=6); ax.invert_yaxis()
    ax.set_xlabel(T_("Píxeles con coherencia ≥ 0,3 (%)", "Pixels with coherence ≥ 0.3 (%)")); ax.set_xlim(0, 100)
    etiqueta_panel(ax, "b")
    print(guardar_formatos(fig, f"{FIG}/fig7_coherencia_cobertura_{idi}"))
    plt.close(fig)
print(f"\nFig. 7 → {FIG}/fig7_coherencia_cobertura_es|en · tabla → {OUT}/coherencia_cobertura_es|en.csv")
