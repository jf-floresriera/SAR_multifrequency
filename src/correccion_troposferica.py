# -*- coding: utf-8 -*-
"""
Corrección troposférica ESTRATIFICADA por regresión fase–altura (Doin et al., 2009) y su VALIDACIÓN
Stratified tropospheric correction by phase–elevation regression (Doin et al., 2009) and its VALIDATION
=====================================================================================================
Por qué / why: el retraso troposférico estratificado crece con la altura y no es dispersivo (igual en C y L). Con 2000 m de
relieve (El Ávila) puede sesgar la componente Vertical y parte de la diferencia de amplitud L − C. No afecta a la coherencia.
Se aplica SOLO a Sentinel-1 y NISAR propios (interferometría). Umbra (banda X) NO se corrige: se usa su amplitud de una sola
fecha, sin interferometría. / Applied ONLY to our Sentinel-1 and NISAR products. Umbra (X) is not corrected: single-date amplitude.

Método / method (por producto, en la grilla común de 0,0008°):
  1) DEM: los *_dem.tif que ya trae HyP3 (01_datos_crudos/sentinel1_hyp3/*/), unidos en la grilla común. No se descarga nada.
  2) Píxeles de AJUSTE: tierra, coherencia ≥ 0,3 y CAMPO LEJANO (> 20 km de las fallas GEM), para que la deformación
     del sismo no se confunda con el efecto de la altura. / fit only on far-field land pixels.
  3) Ajuste robusto LOS = a + k·h (mínimos cuadrados con 3 iteraciones de recorte a 3·MAD). Se resta SOLO k·h; la constante
     la quita después la referencia de campo lejano de cada paso. / only k·h is removed.
  4) Se escribe <producto>_los_tropo_m.tif en la grilla ORIGINAL del producto (desde *_los_iono_m.tif en NISAR).
Validación / validation (tabla troposfera_validacion_{es,en}.csv):
  · k (mm/km) y R² fase–altura en el campo lejano ANTES (si R² ≈ 0 la troposfera estratificada no pesa en ese producto).
  · RMS del campo lejano ANTES y DESPUÉS en bloques de 10 km NO usados para ajustar (validación cruzada en damero): si no
    baja, la corrección no aporta. / held-out far-field RMS before/after (checkerboard cross-validation).
  · Cambio del perfil a 66,95° O (10,40–10,60° N) y cerca de la falla (< 5 km): debe ser pequeño frente a ~400 mm
    (la corrección no debe «comerse» la señal del sismo). / the correction must not remove the earthquake signal.
  · El acuerdo C vs L (Este y Vertical) antes/después lo da `descomp` corrido con USAR_TROPO=True (ver la celda del cuaderno).
Salida / output: 02_procesados/{sentinel1,nisar}/*_los_tropo_m.tif · 02_procesados/troposfera/ · 04_figuras/suplemento/troposfera_fase_altura_{es,en}
Nada de lo existente se sobrescribe: los pasos siguientes usan estos archivos SOLO si se fija USAR_TROPO=True.
Nothing existing is overwritten: later steps use these files ONLY when USAR_TROPO=True.
"""
import glob
import os
import sys as _sys

import numpy as np
import pandas as pd
import rasterio
from rasterio.transform import from_origin
from rasterio.warp import Resampling, reproject

_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else globals().get("SRC", "."))
from comun import T, TXT
from estilo_figuras import aplicar_estilo, etiqueta_panel, exportar

RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
USAR_IONO = globals().get("USAR_IONO", True)
COH_MIN = float(globals().get("COH_MIN", 0.3))
KM_FALLA = 20.0
VR = (-68.20, -66.20, 10.10, 10.90)
DEG = 0.0008
BLOQUE_KM = 10.0
TRANSECTO_LON = -66.95
OUT = f"{RAIZ}/02_procesados/troposfera"
SUP = f"{RAIZ}/04_figuras/suplemento"
os.makedirs(OUT, exist_ok=True); os.makedirs(SUP, exist_ok=True)
n_x, n_y = int(round((VR[1] - VR[0]) / DEG)), int(round((VR[3] - VR[2]) / DEG))
TR = from_origin(VR[0], VR[3], DEG, DEG)
LAT = VR[3] - (np.arange(n_y) + 0.5) * DEG
LON = VR[0] + (np.arange(n_x) + 0.5) * DEG

TXT.update({"tr_h": {"es": "Altura (m)", "en": "Elevation (m)"},
            "tr_los": {"es": "LOS campo lejano (mm)", "en": "Far-field LOS (mm)"},
            "tr_antes": {"es": "antes", "en": "before"}, "tr_desp": {"es": "después", "en": "after"}})


def a_grilla(ruta, metodo=Resampling.bilinear):
    dst = np.full((n_y, n_x), np.nan, "float32")
    with rasterio.open(ruta) as s:
        reproject(rasterio.band(s, 1), dst, src_transform=s.transform, src_crs=s.crs, src_nodata=s.nodata,
                  dst_transform=TR, dst_crs="EPSG:4326", dst_nodata=np.nan, resampling=metodo)
    return dst


# ---------------------------------------------------------------- 1) DEM de HyP3 en la grilla común / HyP3 DEM on the common grid
dems = sorted(glob.glob(f"{RAIZ}/01_datos_crudos/sentinel1_hyp3/*/*_dem.tif"))
if not dems:
    raise SystemExit("No hay *_dem.tif de HyP3 en 01_datos_crudos/sentinel1_hyp3/: sin DEM no se puede corregir / no HyP3 DEM found")
H = np.full((n_y, n_x), np.nan, "float32")
for f in dems:
    h_ = a_grilla(f)
    h_[(h_ < -100) | (h_ > 6000)] = np.nan                    # nodata disfrazado / disguised nodata
    H = np.where(np.isfinite(H), H, h_)
print(f"DEM: {len(dems)} archivos de HyP3 · {100 * np.isfinite(H).mean():.1f} % de la ventana con altura · "
      f"rango p2–p98 = {np.nanpercentile(H, 2):.0f}–{np.nanpercentile(H, 98):.0f} m")

# ---------------------------------------------------------------- máscaras / masks
from mascaras import mascara_tierra
TIERRA = mascara_tierra(RAIZ, TR, (n_y, n_x))
TIERRA = np.ones((n_y, n_x), bool) if TIERRA is None else np.asarray(TIERRA, bool)
import geopandas as gpd
from rasterio.features import rasterize
from scipy.ndimage import distance_transform_edt
_f = gpd.read_file(f"{RAIZ}/01_datos_crudos/mapas_base/mapas_base.gpkg", layer="fallas_activas_gem").to_crs(4326)
_m = rasterize([(g, 1) for g in _f.geometry if g is not None], out_shape=(n_y, n_x), transform=TR, all_touched=True)
DIST = distance_transform_edt(_m == 0, sampling=(DEG * 111.32, DEG * 111.32 * np.cos(np.radians(10.5))))
_b = int(round(BLOQUE_KM / (DEG * 111.32)))
DAMERO = ((np.arange(n_y)[:, None] // _b) + (np.arange(n_x)[None, :] // _b)) % 2      # bloques de 10 km alternos / 10 km checkerboard
PERFIL = np.abs(LON - TRANSECTO_LON) <= 0.004
FILAS_PERFIL = (LAT >= 10.40) & (LAT <= 10.60)


def ajuste_robusto(h, y):
    """LOS = a + k·h por mínimos cuadrados con recorte iterativo a 3·MAD. Devuelve (a, k). / robust linear fit."""
    m = np.ones(h.size, bool)
    a = k = 0.0
    for _ in range(3):
        A = np.c_[np.ones(m.sum()), h[m]]
        a, k = np.linalg.lstsq(A, y[m], rcond=None)[0]
        r = y - (a + k * h)
        s = 1.4826 * np.median(np.abs(r[m] - np.median(r[m])))
        m = np.abs(r - np.median(r[m])) <= 3 * max(s, 1e-6)
    return float(a), float(k)


def rms(v):
    v = v[np.isfinite(v)]
    return float(np.sqrt(np.mean((v - np.median(v)) ** 2))) if v.size else np.nan


# ---------------------------------------------------------------- 2–4) por producto / per product
prods = []
for sensor, carpeta in (("Sentinel-1", "sentinel1"), ("NISAR", "nisar")):
    for f in sorted(glob.glob(f"{RAIZ}/02_procesados/{carpeta}/*_los_m.tif")):
        if f.endswith("_tropo_m.tif") or f.endswith("_iono_m.tif"):
            continue
        pref = f[:-len("_los_m.tif")]
        base = pref + "_los_iono_m.tif" if (sensor == "NISAR" and USAR_IONO and os.path.exists(pref + "_los_iono_m.tif")) else f
        prods.append((sensor, os.path.basename(pref), pref, base))
if not prods:
    raise SystemExit("Sin productos Sentinel-1 / NISAR en 02_procesados / no products")

filas, dispersion = [], {}
for sensor, nombre, pref, base in prods:
    los = a_grilla(base) * 1000.0                                       # mm
    coh = a_grilla(pref + "_coh.tif") if os.path.exists(pref + "_coh.tif") else np.full_like(los, 1.0)
    val = np.isfinite(los) & np.isfinite(H) & TIERRA & (coh >= COH_MIN)
    lej = val & (DIST > KM_FALLA)
    fila = dict(sensor=sensor, producto=nombre, ionosfera_restada=base.endswith("_iono_m.tif"), pix_campo_lejano=int(lej.sum()),
                altura_p5_p95_m=f"{np.nanpercentile(H[lej], 5):.0f}–{np.nanpercentile(H[lej], 95):.0f}" if lej.sum() else "")
    if lej.sum() < 2000 or (np.nanpercentile(H[lej], 95) - np.nanpercentile(H[lej], 5)) < 200:
        fila.update(aplicada=False, motivo="pocos píxeles de campo lejano o poco relieve para ajustar")
        filas.append(fila); print(f"   [–] {nombre}: no ajustable ({fila['motivo']})"); continue
    h, y = H[lej].astype(float), los[lej].astype(float)
    r2 = float(np.corrcoef(h, y)[0, 1] ** 2)
    # validación cruzada en damero: se ajusta con un color y se evalúa en el otro (y viceversa) / checkerboard CV
    rms_a, rms_d = [], []
    for c_ in (0, 1):
        aj, ev = lej & (DAMERO == c_), lej & (DAMERO != c_)
        if aj.sum() < 1000 or ev.sum() < 1000:
            continue
        _, k_ = ajuste_robusto(H[aj].astype(float), los[aj].astype(float))
        rms_a.append(rms(los[ev])); rms_d.append(rms(los[ev] - k_ * H[ev]))
    a, k = ajuste_robusto(h, y)
    corr = k * H                                                         # mm
    # efecto sobre la señal del sismo / effect on the earthquake signal
    cerca = val & (DIST < 5.0)
    dif_cerca = float(np.nanmedian(np.abs(corr[cerca] - np.nanmedian(corr[val])))) if cerca.any() else np.nan
    perf = []
    for lat0 in np.arange(10.40, 10.60, 0.005):
        fm = (LAT >= lat0) & (LAT < lat0 + 0.005)
        bloque = (corr[np.ix_(fm, PERFIL)]); vb = val[np.ix_(fm, PERFIL)]
        if vb.sum() >= 3:
            perf.append(float(np.median(bloque[vb])))
    cambio_perfil = float(np.ptp(perf)) if len(perf) >= 2 else np.nan   # cambio relativo a lo largo del perfil / along-profile change
    fila.update(aplicada=True, k_mm_por_km=round(k * 1000.0, 2), r2_fase_altura_antes=round(r2, 3),
                rms_campo_lejano_antes_mm=round(float(np.mean(rms_a)), 1) if rms_a else np.nan,
                rms_campo_lejano_despues_mm=round(float(np.mean(rms_d)), 1) if rms_d else np.nan,
                cambio_mediano_cerca_falla_mm=round(dif_cerca, 1), cambio_a_lo_largo_perfil_mm=round(cambio_perfil, 1), motivo="")
    if rms_a and rms_d:
        fila["reduccion_rms_pct"] = round(100 * (1 - np.mean(rms_d) / np.mean(rms_a)), 1)
    filas.append(fila)
    dispersion[nombre] = (h, y, k)
    # escribir en la grilla ORIGINAL del producto / write on the product's ORIGINAL grid
    with rasterio.open(base) as s:
        arr = s.read(1).astype("float32"); prof = s.profile
        if s.nodata is not None and np.isfinite(s.nodata):
            arr[arr == s.nodata] = np.nan
        hn = np.full(arr.shape, np.nan, "float32")             # DEM directo a la grilla del producto (no solo la ventana)
        for fd in dems:
            h_ = np.full(arr.shape, np.nan, "float32")
            with rasterio.open(fd) as sd:
                reproject(rasterio.band(sd, 1), h_, src_transform=sd.transform, src_crs=sd.crs, src_nodata=sd.nodata,
                          dst_transform=s.transform, dst_crs=s.crs, dst_nodata=np.nan, resampling=Resampling.bilinear)
            h_[(h_ < -100) | (h_ > 6000)] = np.nan
            hn = np.where(np.isfinite(hn), hn, h_)
    sin_dem = np.isfinite(arr) & ~np.isfinite(hn)
    out = np.where(np.isfinite(hn), arr - (k / 1000.0) * hn, arr)        # m; sin DEM se deja igual / unchanged where no DEM
    fila["pct_sin_dem"] = round(100 * float(sin_dem.sum() / max(np.isfinite(arr).sum(), 1)), 1)
    prof.update(dtype="float32", nodata=np.nan, compress="deflate")
    with rasterio.open(pref + "_los_tropo_m.tif", "w", **prof) as d:
        d.write(out.astype("float32"), 1)
    print(f"   [✓] {nombre}: k = {k * 1000:+.2f} mm/km · R² antes = {r2:.2f} · RMS campo lejano (validación) "
          f"{fila['rms_campo_lejano_antes_mm']} → {fila['rms_campo_lejano_despues_mm']} mm · cambio perfil {cambio_perfil:.0f} mm")

V = pd.DataFrame(filas)
V.to_csv(f"{OUT}/troposfera_validacion_es.csv", index=False)
V.rename(columns={"producto": "product", "ionosfera_restada": "ionosphere_removed", "pix_campo_lejano": "far_field_pixels",
                  "altura_p5_p95_m": "elevation_p5_p95_m", "aplicada": "applied", "motivo": "reason", "k_mm_por_km": "k_mm_per_km",
                  "r2_fase_altura_antes": "r2_phase_elevation_before", "rms_campo_lejano_antes_mm": "far_field_rms_before_mm",
                  "rms_campo_lejano_despues_mm": "far_field_rms_after_mm", "reduccion_rms_pct": "rms_reduction_pct",
                  "cambio_mediano_cerca_falla_mm": "median_change_near_fault_mm", "cambio_a_lo_largo_perfil_mm": "change_along_profile_mm",
                  "pct_sin_dem": "pct_without_dem"}).to_csv(f"{OUT}/troposfera_validacion_en.csv", index=False)
print("\n=== VALIDACIÓN DE LA CORRECCIÓN TROPOSFÉRICA / TROPOSPHERIC CORRECTION VALIDATION ===")
print(V.to_string(index=False))

# ---------------------------------------------------------------- figura de control (suplemento) / check figure
import matplotlib.pyplot as plt
if dispersion:
    for idi in ("es", "en"):
        aplicar_estilo(7)
        n = len(dispersion); nc = min(4, n); nf = int(np.ceil(n / nc))
        fig, axs = plt.subplots(nf, nc, figsize=(180 / 25.4, 42 / 25.4 * nf + 8 / 25.4), squeeze=False)
        for i, (ax, (nom, (h, y, k))) in enumerate(zip(axs.flat, dispersion.items())):
            s = np.random.default_rng(0).choice(h.size, min(h.size, 20000), replace=False)
            ax.scatter(h[s], y[s] - np.median(y), s=0.5, c="#9aa6b2", alpha=0.35, lw=0, rasterized=True, label=T("tr_antes", idi))
            ax.scatter(h[s], y[s] - k * h[s] - np.median(y - k * h), s=0.5, c="#0072B2", alpha=0.35, lw=0, rasterized=True, label=T("tr_desp", idi))
            xx = np.linspace(np.percentile(h, 1), np.percentile(h, 99), 2)
            ax.plot(xx, k * (xx - np.median(h)), c="#D55E00", lw=1)
            ax.set_ylim(*np.percentile(y - np.median(y), [1, 99]) * 1.3)
            ax.set_title(f"{nom.replace('_', ' ')[:30]}\nk = {k * 1000:+.1f} mm/km", fontsize=6, loc="left")
            ax.set_xlabel(T("tr_h", idi), fontsize=6.5)
            if i % nc == 0:
                ax.set_ylabel(T("tr_los", idi), fontsize=6.5)
            etiqueta_panel(ax, "abcdefghijklmnop"[i])
        for ax in list(axs.flat)[n:]:
            ax.set_visible(False)
        axs.flat[0].legend(fontsize=6, markerscale=8, frameon=False, loc="upper right")
        fig.tight_layout()
        print(exportar(fig, f"troposfera_fase_altura_{idi}", SUP, formatos=("pdf", "png")))
        plt.close(fig)
print("\nSiguiente / next: P('descomp', forzar=True, variables={'USAR_TROPO': True, ...}) para comparar C vs L antes/después.")
