# -*- coding: utf-8 -*-
"""
DAÑO vs DEFORMACIÓN Y DISTANCIA A LA FALLA — Fig. 10 / Damage vs deformation and distance to the fault
=======================================================================================================
Por edificio de referencia (HOTOSM + Copernicus EMS; destruido / dañado / sin daño):
  · distancia (km) a la falla activa más cercana (GEM) y a la falla de San Sebastián;
  · gradiente horizontal del desplazamiento LOS (mm/km ≈ µε, proxy de la deformación del terreno) en banda C (Sentinel-1
    descendente) y banda L (NISAR T126D F083, con corrección ionosférica), tras máscara de coherencia ≥ 0,3 y suavizado
    gaussiano (σ = 1,5 píxeles) que ignora los huecos.
Estadística: fracción dañada por intervalos (IC 95 % de Wilson); Kruskal–Wallis y δ de Cliff entre clases; regresión
logística (daño ~ log10 distancia + gradiente L + gradiente C, variables estandarizadas) con razones de momios (IC 95 %) y
AUC con VALIDACIÓN CRUZADA ESPACIAL (bloques de 2 km, 5 grupos) para no inflar el AUC por autocorrelación espacial.
Salidas: 04_figuras/fig10_danio_deformacion_{es,en}.{pdf,eps,tiff,png} ·
         03_resultados/danio_deformacion/{edificios_variables.csv, tabla_clases_{es,en}.csv, tabla_logistica_{es,en}.csv}
"""
import ast
import glob
import os
import sys as _sys

import numpy as np
import pandas as pd

_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else globals().get("SRC", "."))
RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
COH_MIN = float(globals().get("COH_MIN", 0.3))
BLOQUE_KM = float(globals().get("BLOQUE_KM", 2.0))
REUSAR = bool(globals().get("REUSAR", False))          # True: reutiliza edificios_variables.csv (solo rehacer figura/estadística)
OUT = f"{RAIZ}/03_resultados/danio_deformacion"; FIG = f"{RAIZ}/04_figuras"
os.makedirs(OUT, exist_ok=True)
CLASES = ["destruido", "dañado", "sin_daño"]
CLASES_EN = {"destruido": "destroyed", "dañado": "damaged", "sin_daño": "undamaged"}
COL = {"destruido": "#D55E00", "dañado": "#E69F00", "sin_daño": "#0072B2"}

_src = os.path.join(os.path.dirname(os.path.abspath(globals().get("__file__", "danio_deformacion.py"))), "indices_banda_x.py")
_ns = {"np": np, "N_BOOT": 1000}
for _n in ast.parse(open(_src, encoding="utf-8").read()).body:
    if isinstance(_n, ast.FunctionDef) and _n.name in ("cliff_delta", "magnitud"):
        exec(compile(ast.Module([_n], []), "indices_banda_x.py", "exec"), _ns)
cliff_delta, magnitud = _ns["cliff_delta"], _ns["magnitud"]

# ------------------------------------------------------------------ 1) edificios
import geopandas as gpd
ed = gpd.read_file(f"{RAIZ}/01_datos_crudos/danio_referencia/danio_referencia.gpkg", layer="edificios_danio")
ed = ed[ed.clase.isin(CLASES)].explode(index_parts=False)
ed = ed[[not (g.geom_type == "Polygon" and len(g.exterior.coords) == 7) for g in ed.geometry]].to_crs(32619)
ed = ed[(ed.area > 20) & (ed.area < 20000)].reset_index(drop=True)
cen = ed.geometry.centroid
E = pd.DataFrame(dict(x=cen.x, y=cen.y, clase=ed.clase.values, fuente=ed.get("fuente", pd.Series([""] * len(ed))).values))
lon, lat = gpd.GeoSeries(cen, crs=32619).to_crs(4326).x.values, gpd.GeoSeries(cen, crs=32619).to_crs(4326).y.values
E["lon"], E["lat"] = lon, lat
print(f"Edificios / buildings: {len(E):,} · " + " · ".join(f"{c} {int((E.clase == c).sum()):,}" for c in CLASES))

# ------------------------------------------------------------------ 2) distancia a las fallas
F = gpd.read_file(f"{RAIZ}/01_datos_crudos/mapas_base/mapas_base.gpkg", layer="fallas_activas_gem").to_crs(32619)
F = F[F.geometry.notna()]
from shapely.ops import unary_union
from shapely.geometry import Point
todas = unary_union(F.geometry.values)
ss = F[F["name"].astype(str).str.contains("San Sebasti", case=False, na=False)]
ss_u = unary_union(ss.geometry.values) if len(ss) else todas
_csv = f"{OUT}/edificios_variables.csv"
if REUSAR and os.path.exists(_csv):
    E = pd.read_csv(_csv); print("   (variables por edificio reutilizadas / reused)")
else:
    pts = [Point(a, b) for a, b in zip(E.x, E.y)]
    E["dist_falla_km"] = [todas.distance(p) / 1000 for p in pts]
    E["dist_san_sebastian_km"] = [ss_u.distance(p) / 1000 for p in pts]

# ------------------------------------------------------------------ 3) gradiente LOS por banda
import rasterio
from scipy.ndimage import gaussian_filter
from pyproj import Transformer


def gradiente(ruta_los, ruta_coh, sigma=1.5):
    with rasterio.open(ruta_los) as s:
        a = s.read(1).astype("float64"); tr, crs = s.transform, s.crs
        nd = s.nodata
    a[(a == 0) | ((a == nd) if nd is not None else False)] = np.nan
    if ruta_coh and os.path.exists(ruta_coh):
        with rasterio.open(ruta_coh) as s:
            c = s.read(1).astype("float64")
        if c.shape == a.shape:
            a[~(c >= COH_MIN)] = np.nan
    a *= 1000.0                                                   # mm
    v = np.isfinite(a)
    num = gaussian_filter(np.where(v, a, 0), sigma); den = gaussian_filter(v.astype(float), sigma)
    s_ = np.where(den > 0.3, num / np.maximum(den, 1e-6), np.nan)  # suavizado que ignora huecos / nan-aware smoothing
    if crs.to_epsg() == 4326:
        dx = abs(tr.a) * 111.32 * np.cos(np.radians(10.55)); dy = abs(tr.e) * 111.32   # km por píxel
    else:
        dx, dy = abs(tr.a) / 1000, abs(tr.e) / 1000
    gy, gx = np.gradient(s_, dy, dx)
    g = np.hypot(gx, gy); g[~v] = np.nan                         # mm/km
    return g, tr, crs


def muestrear(g, tr, crs):
    t = Transformer.from_crs(32619, crs, always_xy=True)
    xs, ys = t.transform(E.x.values, E.y.values)
    cols, rows = ~tr * (np.asarray(xs), np.asarray(ys))
    r, c = np.floor(rows).astype(int), np.floor(cols).astype(int)
    ok = (r >= 0) & (c >= 0) & (r < g.shape[0]) & (c < g.shape[1])
    out = np.full(len(E), np.nan); out[ok] = g[r[ok], c[ok]]
    return out


PRODUCTOS = {"C": (f"{RAIZ}/02_procesados/mosaicos/S1_MOSAICO_DESC_20260618_20260625_los_m.tif",
                   f"{RAIZ}/02_procesados/mosaicos/S1_MOSAICO_DESC_20260618_20260625_coh.tif", "Sentinel-1 DESC"),
             "L": (f"{RAIZ}/02_procesados/nisar/NISAR_T126D_F083_20260622_20260704_los_iono_m.tif",
                   f"{RAIZ}/02_procesados/nisar/NISAR_T126D_F083_20260622_20260704_coh.tif", "NISAR T126D")}
GR = {}
for b, (fl, fc, lab) in PRODUCTOS.items():
    g, tr, crs = gradiente(fl, fc)
    GR[b] = (g, tr, crs)
    if not (REUSAR and f"grad_{b}_mm_km" in E):
        E[f"grad_{b}_mm_km"] = muestrear(g, tr, crs)
    print(f"   gradiente {b} ({lab}): {np.isfinite(E[f'grad_{b}_mm_km']).mean():.0%} de los edificios con dato · mediana "
          f"{np.nanmedian(E[f'grad_{b}_mm_km']):.1f} mm/km")
E["danio"] = (E.clase != "sin_daño").astype(int)
E["destruido"] = (E.clase == "destruido").astype(int)
E["solo_danado"] = (E.clase == "dañado").astype(int)          # clases EXCLUYENTES para las curvas / mutually exclusive classes
E["bloque"] = (np.floor(E.x / (BLOQUE_KM * 1000)).astype(int).astype(str) + "_" + np.floor(E.y / (BLOQUE_KM * 1000)).astype(int).astype(str))
E.to_csv(f"{OUT}/edificios_variables.csv", index=False)

# ------------------------------------------------------------------ 4) comparación entre clases
from scipy.stats import kruskal
VARS = {"dist_falla_km": ("Distancia a la falla (km)", "Distance to fault (km)"),
        "dist_san_sebastian_km": ("Distancia a San Sebastián (km)", "Distance to San Sebastián (km)"),
        "grad_C_mm_km": ("Gradiente LOS banda C (mm/km)", "C-band LOS gradient (mm/km)"),
        "grad_L_mm_km": ("Gradiente LOS banda L (mm/km)", "L-band LOS gradient (mm/km)")}
filas = []
for v, (nes, nen) in VARS.items():
    g_ = [E.loc[E.clase == c, v].dropna().values for c in CLASES]
    if min(len(x) for x in g_) < 5:
        continue
    H, p = kruskal(*g_)
    d1, l1, h1 = cliff_delta(g_[0], g_[2]); d2, l2, h2 = cliff_delta(np.r_[g_[0], g_[1]], g_[2])
    filas.append(dict(variable=nes, variable_en=nen, mediana_destruido=np.median(g_[0]), mediana_danado=np.median(g_[1]),
                      mediana_sin_dano=np.median(g_[2]), n_destruido=len(g_[0]), n_danado=len(g_[1]), n_sin_dano=len(g_[2]), H=H, p=p,
                      delta_destruido_vs_sin=d1, ic95_dest=f"[{l1:.2f}, {h1:.2f}]", delta_danio_vs_sin=d2, ic95_danio=f"[{l2:.2f}, {h2:.2f}]"))
TC = pd.DataFrame(filas)
TC.drop(columns="variable_en").round(4).to_csv(f"{OUT}/tabla_clases_es.csv", index=False)
TC.drop(columns="variable").rename(columns={"variable_en": "variable", "mediana_destruido": "median_destroyed", "mediana_danado": "median_damaged",
                                            "mediana_sin_dano": "median_undamaged", "n_destruido": "n_destroyed", "n_danado": "n_damaged",
                                            "n_sin_dano": "n_undamaged", "delta_destruido_vs_sin": "delta_destroyed_vs_undamaged",
                                            "ic95_dest": "ci95_destroyed", "delta_danio_vs_sin": "delta_damage_vs_undamaged",
                                            "ic95_danio": "ci95_damage"}).round(4).to_csv(f"{OUT}/tabla_clases_en.csv", index=False)
print("\n=== Clases / classes ===\n" + TC[["variable", "mediana_destruido", "mediana_danado", "mediana_sin_dano", "p", "delta_destruido_vs_sin",
                                          "ic95_dest", "delta_danio_vs_sin"]].round(3).to_string(index=False))

# ------------------------------------------------------------------ 5) regresión logística con validación cruzada espacial
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, roc_curve
from sklearn.model_selection import GroupKFold
import statsmodels.api as sm

E["log_dist"] = np.log10(E.dist_falla_km.clip(lower=0.05))
MODELOS = {"distancia": ["log_dist"], "gradiente L": ["grad_L_mm_km"], "gradiente C": ["grad_C_mm_km"],
           "distancia + gradiente L": ["log_dist", "grad_L_mm_km"], "distancia + gradientes C y L": ["log_dist", "grad_L_mm_km", "grad_C_mm_km"]}
MOD_EN = {"distancia": "distance", "gradiente L": "L gradient", "gradiente C": "C gradient", "distancia + gradiente L": "distance + L gradient",
          "distancia + gradientes C y L": "distance + C and L gradients"}
tab, ROC = [], {}
for objetivo in ("danio", "destruido"):
    for nom, xs in MODELOS.items():
        D = E.dropna(subset=xs).copy()
        if objetivo == "destruido":
            D = D[D.clase != "dañado"]
        if D[objetivo].sum() < 20:
            continue
        X = (D[xs] - D[xs].mean()) / D[xs].std(); y = D[objetivo].values
        oof = np.full(len(D), np.nan); aucs = []
        for tr_i, te_i in GroupKFold(n_splits=5).split(X, y, D.bloque):
            m = LogisticRegression(max_iter=1000).fit(X.iloc[tr_i], y[tr_i])
            oof[te_i] = m.predict_proba(X.iloc[te_i])[:, 1]
            if len(set(y[te_i])) == 2:
                aucs.append(roc_auc_score(y[te_i], oof[te_i]))
        auc = roc_auc_score(y, oof)
        fit = sm.Logit(y, sm.add_constant(X)).fit(disp=0)
        ors = "; ".join(f"{v}: {np.exp(fit.params[v]):.2f} [{np.exp(fit.conf_int().loc[v, 0]):.2f}, {np.exp(fit.conf_int().loc[v, 1]):.2f}]" for v in xs)
        tab.append(dict(objetivo=objetivo, modelo=nom, model=MOD_EN[nom], n=len(D), n_positivos=int(y.sum()), auc_cv_espacial=auc,
                        auc_pliegues_media=np.mean(aucs), auc_pliegues_de=np.std(aucs), razon_momios_por_1DE=ors,
                        pseudo_r2=fit.prsquared))
        if objetivo == "danio":
            ROC[nom] = roc_curve(y, oof)[:2] + (auc,)
TL = pd.DataFrame(tab)
TL.drop(columns="model").round(4).to_csv(f"{OUT}/tabla_logistica_es.csv", index=False)
TL.drop(columns="modelo").rename(columns={"objetivo": "target", "n_positivos": "n_positive", "auc_cv_espacial": "auc_spatial_cv",
                                          "auc_pliegues_media": "auc_fold_mean", "auc_pliegues_de": "auc_fold_sd",
                                          "razon_momios_por_1DE": "odds_ratio_per_1SD"}).replace({"danio": "damage", "destruido": "destroyed"}).round(4).to_csv(f"{OUT}/tabla_logistica_en.csv", index=False)
print("\n=== Regresión logística (AUC con validación cruzada espacial, bloques de "
      f"{BLOQUE_KM:g} km) ===\n" + TL[["objetivo", "modelo", "n", "n_positivos", "auc_cv_espacial", "auc_pliegues_de", "razon_momios_por_1DE"]].round(3).to_string(index=False))

# ------------------------------------------------------------------ 6) Fig. 10
import matplotlib
import matplotlib.pyplot as plt
from estilo_figuras import aplicar_estilo, etiqueta_panel, guardar_formatos, CMAPS, ESTILO_FALLA
aplicar_estilo()


def wilson(k, n, z=1.96):
    if n == 0:
        return np.nan, np.nan, np.nan
    p = k / n; d = 1 + z ** 2 / n; c = (p + z ** 2 / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z ** 2 / (4 * n ** 2)) / d
    return p, c - h, c + h


def por_intervalos(v, objetivo, bordes):
    r = []
    for a, b in zip(bordes[:-1], bordes[1:]):
        m = (E[v] >= a) & (E[v] < b)
        k, n = int(E.loc[m, objetivo].sum()), int(m.sum())
        r.append(((a + b) / 2, n) + wilson(k, n))
    return np.array(r, float)


VENT = (-67.06, -66.84, 10.585, 10.625)                              # costa Catia La Mar – Caraballeda
for idi in ("es", "en"):
    T_ = (lambda es, en: es if idi == "es" else en)
    fig = plt.figure(figsize=(7.2, 3.95))
    gsp = fig.add_gridspec(2, 3, height_ratios=[0.56, 1], hspace=0.30, wspace=0.42, left=0.07, right=0.99, top=0.975, bottom=0.115)
    # (a) mapa: gradiente L + edificios destruidos + fallas
    ax = fig.add_subplot(gsp[0, :])
    g, tr, crs = GR["L"]
    t = Transformer.from_crs(4326, crs, always_xy=True)
    x0, y0 = t.transform(VENT[0], VENT[2]); x1, y1 = t.transform(VENT[1], VENT[3])
    c0, r1 = ~tr * (x0, y0); c1, r0 = ~tr * (x1, y1)
    r0, r1, c0, c1 = int(max(r0, 0)), int(r1), int(max(c0, 0)), int(c1)
    sub = g[r0:r1, c0:c1]
    ext = (tr * (c0, r1))[0], (tr * (c1, r1))[0], (tr * (c0, r1))[1], (tr * (c0, r0))[1]
    # gradiente en GRISES: no compite con los colores de las clases de daño / greys: does not clash with damage-class colours
    from matplotlib.colors import ListedColormap
    _morado = ListedColormap(matplotlib.colormaps["Purples"](np.linspace(0.08, 0.95, 256)))   # claro → morado oscuro
    im = ax.imshow(sub, extent=ext, cmap=_morado, vmin=0, vmax=np.nanpercentile(sub, 98), interpolation="antialiased")
    to = Transformer.from_crs(32619, crs, always_xy=True)
    for cl, ms in (("sin_daño", 0.12), ("dañado", 0.7), ("destruido", 3.0)):
        s_ = E[E.clase == cl]; xx, yy = to.transform(s_.x.values, s_.y.values)
        ax.scatter(xx, yy, s=ms, c=COL[cl], lw=0, label=T_(cl.replace("_", " "), CLASES_EN[cl]), zorder=3)
    Fl = F.to_crs(crs)
    Fl.plot(ax=ax, **ESTILO_FALLA) if isinstance(ESTILO_FALLA, dict) else Fl.plot(ax=ax, color="k", lw=1)
    ax.set_xlim(ext[0], ext[1]); ax.set_ylim(ext[2], ext[3]); ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect("equal")
    cax = ax.inset_axes([0.60, 0.88, 0.22, 0.05])                  # barra sobre el mar / colour bar over the sea
    cb = fig.colorbar(im, cax=cax, orientation="horizontal"); cb.ax.tick_params(labelsize=5.5, length=2, pad=1)
    cb.set_label(T_("Gradiente LOS banda L (mm/km)", "L-band LOS gradient (mm/km)"), fontsize=6, labelpad=1,
                 bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.85))
    ax.legend(loc="upper left", fontsize=6, markerscale=4, frameon=False, ncol=3, bbox_to_anchor=(0.0, 1.0), handletextpad=0.2, columnspacing=0.8)
    etiqueta_panel(ax, "a")
    # (b) fracción dañada vs distancia a la falla
    ax = fig.add_subplot(gsp[1, 0])
    for obj, cl, lab in (("solo_danado", "#E69F00", T_("dañado", "damaged")), ("destruido", "#D55E00", T_("destruido", "destroyed"))):
        R = por_intervalos("dist_falla_km", obj, np.array([0, 0.5, 1, 1.5, 2, 3, 4, 6, 10]))
        ok = R[:, 1] >= 30
        ax.plot(R[ok, 0], R[ok, 2] * 100, "o-", color=cl, ms=3, lw=1, label=lab)
        ax.fill_between(R[ok, 0], R[ok, 3] * 100, R[ok, 4] * 100, color=cl, alpha=0.2, lw=0)
    ax.set_xlabel(T_("Distancia a la falla (km)", "Distance to fault (km)")); ax.set_ylabel(T_("Edificios de cada clase (%)", "Buildings per class (%)"))
    ax.legend(fontsize=5.5, frameon=False); etiqueta_panel(ax, "b")
    # (c) fracción dañada vs gradiente
    ax = fig.add_subplot(gsp[1, 1])
    for b, cl in (("L", "#009E73"), ("C", "#56B4E9")):
        v = f"grad_{b}_mm_km"; q = np.nanpercentile(E[v], np.linspace(0, 100, 9)); q[-1] += 1e-9
        R = por_intervalos(v, "danio", q); ok = R[:, 1] >= 30
        ax.plot(R[ok, 0], R[ok, 2] * 100, "o-", color=cl, ms=3, lw=1, label=T_(f"banda {b}", f"{b}-band"))
        ax.fill_between(R[ok, 0], R[ok, 3] * 100, R[ok, 4] * 100, color=cl, alpha=0.2, lw=0)
    ax.set_xlabel(T_("Gradiente LOS (mm/km)", "LOS gradient (mm/km)")); ax.set_ylabel(T_("Con daño: dañados + destruidos (%)", "With damage: damaged + destroyed (%)"))
    ax.legend(fontsize=5.5, frameon=False); etiqueta_panel(ax, "c")
    # (d) curvas ROC con validación cruzada espacial
    ax = fig.add_subplot(gsp[1, 2])
    estilos = {"distancia": ("#000000", "-"), "gradiente L": ("#009E73", "-"), "gradiente C": ("#56B4E9", "-"),
               "distancia + gradientes C y L": ("#CC79A7", "--")}
    for nom, (cl, ls) in estilos.items():
        if nom in ROC:
            fpr, tpr, auc = ROC[nom]
            ax.plot(fpr, tpr, color=cl, ls=ls, lw=1, label=f"{T_(nom, MOD_EN[nom])} ({auc:.2f})")
    ax.plot([0, 1], [0, 1], color="0.6", lw=0.6, ls=":")
    ax.set_xlabel(T_("Falsos positivos", "False positive rate")); ax.set_ylabel(T_("Verdaderos positivos", "True positive rate"))
    ax.legend(fontsize=5, frameon=False, loc="upper left", title=T_("AUC (validación espacial)", "AUC (spatial CV)"), title_fontsize=5.5,
              handlelength=1.4, borderaxespad=0.2)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1.25); ax.set_yticks([0, 0.25, 0.5, 0.75, 1]); etiqueta_panel(ax, "d")
    print(guardar_formatos(fig, f"{FIG}/fig10_danio_deformacion_{idi}"))
    plt.close(fig)
print(f"\nFig. 10 → {FIG}/fig10_danio_deformacion_es|en · tablas → {OUT}")
