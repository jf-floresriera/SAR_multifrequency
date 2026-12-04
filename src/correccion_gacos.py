# -*- coding: utf-8 -*-
"""
Corrección troposférica con GACOS (Yu et al., 2018) y su validación / GACOS tropospheric correction and validation
==================================================================================================================
GACOS calcula el retraso troposférico cenital (ZTD) con el modelo meteorológico ECMWF de alta resolución y un modelo de
descomposición troposférica iterativa, SIN usar el interferograma: no puede absorber la deformación del sismo (a diferencia
de la regresión fase–altura, que se probó y no se adoptó; ver `tropo`). / GACOS does not use the interferogram.

Entrada / input: 01_datos_crudos/gacos/<subcarpeta>/AAAAMMDD.ztd.tif (GeoTIFF) o AAAAMMDD.ztd + .rsc (binario)
  Subcarpetas (una por solicitud, el nombre debe contener el código de la pasada):
  1_S1_025D · 2_S1_033A · 3_N061A · 4_N162A · 5_N126D · 6_N054D
Método / method, por producto (Sentinel-1 y NISAR propios):
  dZTD = ZTD(fecha secundaria) − ZTD(fecha de referencia)       [m, cenital]
  retraso en LOS = dZTD / cos(θ), con cos(θ) = componente vertical del vector de mirada (*_losU.tif)
  Un retraso alarga el camino = aparente alejamiento del satélite; con LOS + = hacia el satélite:
  LOS corregida = LOS + SIGNO · dZTD / cos(θ), SIGNO = +1 (se informa también el resultado con −1 como control).
Salida / output: *_los_gacos_m.tif (ADOPTADA: los pasos la usan con CORR_TROPO="gacos", ver troposfera_modo.py) y
  02_procesados/troposfera/gacos_validacion_{es,en}.csv
Validación: RMS del campo lejano (> 20 km de fallas, tierra, coh ≥ 0,3) antes y después; cambio del perfil a 66,95° O;
  el acuerdo C vs L lo da `descomp` con CORR_TROPO="gacos" frente a "ninguna" (celda C1g del cuaderno).
"""
import glob
import os
import re
import sys as _sys

import numpy as np
import pandas as pd
import rasterio
from rasterio.io import MemoryFile
from rasterio.transform import from_origin
from rasterio.warp import Resampling, reproject

_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else globals().get("SRC", "."))

RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
USAR_IONO = globals().get("USAR_IONO", True)
SIGNO = float(globals().get("SIGNO_GACOS", 1.0))
COH_MIN, KM_FALLA = 0.3, 20.0
VR, DEG = (-68.20, -66.20, 10.10, 10.90), 0.0008
GAC = f"{RAIZ}/01_datos_crudos/gacos"
OUT = f"{RAIZ}/02_procesados/troposfera"
os.makedirs(OUT, exist_ok=True)
if not os.path.isdir(GAC) or not glob.glob(f"{GAC}/*/*"):
    raise SystemExit(f"No hay archivos de GACOS en {GAC}/<subcarpeta>/ (ver instrucciones en el encabezado) / no GACOS files")
n_x, n_y = int(round((VR[1] - VR[0]) / DEG)), int(round((VR[3] - VR[2]) / DEG))
TR = from_origin(VR[0], VR[3], DEG, DEG)
LAT = VR[3] - (np.arange(n_y) + 0.5) * DEG
LON = VR[0] + (np.arange(n_x) + 0.5) * DEG


def leer_ztd(ruta):
    """Devuelve (arreglo m, transform, crs) desde GeoTIFF o binario .ztd + .rsc de GACOS."""
    if ruta.lower().endswith((".tif", ".tiff")):
        with rasterio.open(ruta) as s:
            a = s.read(1).astype("float32")
            if s.nodata is not None:
                a[a == s.nodata] = np.nan
            return a, s.transform, s.crs
    rsc = {}
    for linea in open(ruta + ".rsc"):
        p = linea.split()
        if len(p) >= 2:
            rsc[p[0].upper()] = p[1]
    w, h = int(rsc["WIDTH"]), int(rsc["FILE_LENGTH"])
    a = np.fromfile(ruta, dtype="<f4", count=w * h).reshape(h, w)
    a[a == 0] = np.nan
    x0, y0 = float(rsc["X_FIRST"]), float(rsc["Y_FIRST"])
    dx, dy = float(rsc["X_STEP"]), float(rsc["Y_STEP"])
    return a, from_origin(x0 - dx / 2, y0 - dy / 2 if dy < 0 else y0, dx, abs(dy)), "EPSG:4326"


def buscar_ztd(carpeta, fecha):
    c = [f for f in glob.glob(f"{carpeta}/*{fecha}*") if not f.endswith(".rsc") and re.search(r"\.ztd(\.tif{1,2})?$|\.tif{1,2}$", f, re.I)]
    return sorted(c, key=lambda f: (not f.lower().endswith((".tif", ".tiff")), f))[0] if c else None


def a_grilla_destino(a, tr, crs, dst_shape, dst_tr, dst_crs):
    out = np.full(dst_shape, np.nan, "float32")
    reproject(a, out, src_transform=tr, src_crs=crs, dst_transform=dst_tr, dst_crs=dst_crs,
              src_nodata=np.nan, dst_nodata=np.nan, resampling=Resampling.bilinear)
    return out


def a_grilla(ruta):
    with rasterio.open(ruta) as s:
        dst = np.full((n_y, n_x), np.nan, "float32")
        reproject(rasterio.band(s, 1), dst, src_transform=s.transform, src_crs=s.crs, src_nodata=s.nodata,
                  dst_transform=TR, dst_crs="EPSG:4326", dst_nodata=np.nan, resampling=Resampling.bilinear)
    return dst


# máscaras / masks
from mascaras import mascara_tierra
TIERRA = mascara_tierra(RAIZ, TR, (n_y, n_x))
TIERRA = np.ones((n_y, n_x), bool) if TIERRA is None else np.asarray(TIERRA, bool)
import geopandas as gpd
from rasterio.features import rasterize
from scipy.ndimage import distance_transform_edt
_f = gpd.read_file(f"{RAIZ}/01_datos_crudos/mapas_base/mapas_base.gpkg", layer="fallas_activas_gem").to_crs(4326)
_m = rasterize([(g, 1) for g in _f.geometry if g is not None], out_shape=(n_y, n_x), transform=TR, all_touched=True)
DIST = distance_transform_edt(_m == 0, sampling=(DEG * 111.32, DEG * 111.32 * np.cos(np.radians(10.5))))
PERFIL = np.abs(LON - (-66.95)) <= 0.004


def rms(v):
    v = v[np.isfinite(v)]
    return float(np.sqrt(np.mean((v - np.median(v)) ** 2))) if v.size else np.nan


def cambio_perfil(c, val):
    perf = []
    for lat0 in np.arange(10.40, 10.60, 0.005):
        fm = (LAT >= lat0) & (LAT < lat0 + 0.005)
        b, vb = c[np.ix_(fm, PERFIL)], val[np.ix_(fm, PERFIL)] & np.isfinite(c[np.ix_(fm, PERFIL)])
        if vb.sum() >= 3:
            perf.append(float(np.median(b[vb])))
    return float(np.ptp(perf)) if len(perf) >= 2 else np.nan


CLAVE = {"S1_20260618_20260625_0B32": "025D", "S1_20260618_20260625_9346": "033A"}
filas = []
for sensor, carpeta in (("Sentinel-1", "sentinel1"), ("NISAR", "nisar")):
    for f in sorted(glob.glob(f"{RAIZ}/02_procesados/{carpeta}/*_los_m.tif")):
        pref = f[:-len("_los_m.tif")]; nombre = os.path.basename(pref)
        fechas = re.findall(r"(20\d{6})", nombre)
        if len(fechas) < 2:
            continue
        clave = CLAVE.get(nombre) or (re.search(r"_T(\d{3}[AD])_", nombre) or [None, None])[1]
        sub = [d for d in glob.glob(f"{GAC}/*") if os.path.isdir(d) and clave and clave in os.path.basename(d).upper()]
        fila = dict(sensor=sensor, producto=nombre, pasada=clave, fecha_ref=fechas[0], fecha_sec=fechas[-1])
        z1 = buscar_ztd(sub[0], fechas[0]) if sub else None
        z2 = buscar_ztd(sub[0], fechas[-1]) if sub else None
        if not (z1 and z2):
            fila.update(aplicada=False, motivo=f"faltan mapas GACOS ({'sin carpeta' if not sub else 'fechas'})")
            filas.append(fila); print(f"   [–] {nombre}: {fila['motivo']}"); continue
        base = pref + "_los_iono_m.tif" if (sensor == "NISAR" and USAR_IONO and os.path.exists(pref + "_los_iono_m.tif")) else f
        with rasterio.open(base) as s:
            los = s.read(1).astype("float32"); prof = s.profile; dtr, dcrs, shp = s.transform, s.crs, s.shape
            if s.nodata is not None and np.isfinite(s.nodata):
                los[los == s.nodata] = np.nan
        a1, t1, c1 = leer_ztd(z1); a2, t2, c2 = leer_ztd(z2)
        dz = a_grilla_destino(a2, t2, c2, shp, dtr, dcrs) - a_grilla_destino(a1, t1, c1, shp, dtr, dcrs)
        with rasterio.open(pref + "_losU.tif") as s:
            cu = np.full(shp, np.nan, "float32")
            reproject(rasterio.band(s, 1), cu, src_transform=s.transform, src_crs=s.crs, dst_transform=dtr, dst_crs=dcrs,
                      src_nodata=s.nodata, dst_nodata=np.nan, resampling=Resampling.bilinear)
        cu = np.where(np.abs(cu) > 0.2, np.abs(cu), np.nan)
        corr = dz / cu                                                      # m, retraso en LOS / LOS delay
        out = np.where(np.isfinite(corr), los + SIGNO * corr, los)
        prof.update(dtype="float32", nodata=np.nan, compress="deflate")
        with rasterio.open(pref + "_los_gacos_m.tif", "w", **prof) as d:
            d.write(out.astype("float32"), 1)
        # validación en la grilla común / validation on the common grid
        with MemoryFile() as mf:
            with mf.open(**prof) as d:
                d.write(corr.astype("float32"), 1)
            with mf.open() as d:
                cg = np.full((n_y, n_x), np.nan, "float32")
                reproject(rasterio.band(d, 1), cg, src_transform=d.transform, src_crs=d.crs, dst_transform=TR,
                          dst_crs="EPSG:4326", src_nodata=np.nan, dst_nodata=np.nan, resampling=Resampling.bilinear)
        L = a_grilla(base) * 1000.0; cg = cg * 1000.0
        coh = a_grilla(pref + "_coh.tif") if os.path.exists(pref + "_coh.tif") else np.ones_like(L)
        val = np.isfinite(L) & TIERRA & (coh >= COH_MIN) & np.isfinite(cg)
        lej = val & (DIST > KM_FALLA)
        fila.update(aplicada=True, pix_campo_lejano=int(lej.sum()),
                    dztd_los_p5_p95_mm=f"{np.nanpercentile(cg[val], 5):.0f} a {np.nanpercentile(cg[val], 95):.0f}" if val.any() else "",
                    rms_campo_lejano_antes_mm=round(rms(L[lej]), 1),
                    rms_campo_lejano_despues_mm=round(rms(L[lej] + SIGNO * cg[lej]), 1),
                    rms_con_signo_opuesto_mm=round(rms(L[lej] - SIGNO * cg[lej]), 1),
                    cambio_a_lo_largo_perfil_mm=round(cambio_perfil(SIGNO * cg, val), 1),
                    pct_sin_gacos=round(100 * float((np.isfinite(los) & ~np.isfinite(corr)).sum() / max(np.isfinite(los).sum(), 1)), 1),
                    motivo="")
        if fila["rms_campo_lejano_antes_mm"] > 0:
            fila["reduccion_rms_pct"] = round(100 * (1 - fila["rms_campo_lejano_despues_mm"] / fila["rms_campo_lejano_antes_mm"]), 1)
        filas.append(fila)
        print(f"   [✓] {nombre}: RMS campo lejano {fila['rms_campo_lejano_antes_mm']} → {fila['rms_campo_lejano_despues_mm']} mm "
              f"(signo opuesto: {fila['rms_con_signo_opuesto_mm']}) · cambio perfil {fila['cambio_a_lo_largo_perfil_mm']} mm")

V = pd.DataFrame(filas)
V.to_csv(f"{OUT}/gacos_validacion_es.csv", index=False)
V.rename(columns={"producto": "product", "pasada": "track", "fecha_ref": "ref_date", "fecha_sec": "sec_date", "aplicada": "applied",
                  "motivo": "reason", "pix_campo_lejano": "far_field_pixels", "dztd_los_p5_p95_mm": "los_delay_p5_p95_mm",
                  "rms_campo_lejano_antes_mm": "far_field_rms_before_mm", "rms_campo_lejano_despues_mm": "far_field_rms_after_mm",
                  "rms_con_signo_opuesto_mm": "rms_opposite_sign_mm", "cambio_a_lo_largo_perfil_mm": "change_along_profile_mm",
                  "pct_sin_gacos": "pct_without_gacos", "reduccion_rms_pct": "rms_reduction_pct"}).to_csv(f"{OUT}/gacos_validacion_en.csv", index=False)
print("\n=== VALIDACIÓN GACOS / GACOS VALIDATION ===")
print(V.to_string(index=False))
