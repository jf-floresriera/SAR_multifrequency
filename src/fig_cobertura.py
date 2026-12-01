# -*- coding: utf-8 -*-
"""
MAPA DE COBERTURA Y GEOMETRÍA DE ADQUISICIÓN (Fig. 2a o S1) · ES/EN / Coverage and acquisition-geometry map
=========================================================================================================
Inspirado en las figuras de contexto de artículos InSAR (p. ej. hielo fijo en Cambridge Bay, Remote Sensing): fondo de relieve en gris,
huella REAL de cada producto usado (contorno de los píxeles con dato, no el rectángulo nominal), zona de estudio, recuadro de ubicación y
un panel de GEOMETRÍA por sensor/dirección con la dirección de vuelo (heading), la dirección de mirada (look) y el ángulo de incidencia
medio, calculados de los vectores de mirada de cada producto.
  (a) Ubicación (Sudamérica/Caribe) · (b) Huellas sobre relieve · (c) Geometría por sensor y dirección
Lee: 02_procesados/{sentinel1,nisar,ucsd}/*_los_m.tif (+ _losE/_losN/_losU), 01_datos_crudos/sentinel1_hyp3/*/*_dem.tif (relieve),
     inventario_2026/umbra_inventario/umbra_huellas.geojson (Umbra), 01_datos_crudos/mapas_base/mapas_base.gpkg (países, fallas, epicentros)
Salida: 04_figuras/borradores/fig_cobertura_{es,en}.{pdf,tiff,png}
"""
import glob
import os
import re
import sys as _sys

import numpy as np
import rasterio
from rasterio.enums import Resampling
from rasterio.features import shapes
from rasterio.transform import from_origin
from rasterio.warp import reproject

_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else globals().get("SRC", "."))
from comun import T, TXT
from estilo_figuras import aplicar_estilo, etiqueta_panel, exportar, contexto_mapa, OKABE_ITO
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle
from shapely.geometry import shape, box
from shapely.ops import unary_union

RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
TRAB = globals().get("TRABAJO", os.path.join(os.path.dirname(RAIZ), "inventario_2026"))
FIG = f"{RAIZ}/04_figuras/borradores"
os.makedirs(FIG, exist_ok=True)
WIN = globals().get("VENTANA_COBERTURA", (-69.9, -64.9, 9.5, 12.3))   # 01-dic: recorte fijo 9,5–12,3°N (antes: todas las huellas)
CIUDADES = {"Caracas": (-66.904, 10.488), "La Guaira": (-66.934, 10.601), "Puerto Cabello": (-68.012, 10.473),
            "Valencia": (-68.004, 10.162), "Maracay": (-67.596, 10.247), "Higuerote": (-66.099, 10.484)}
ZONA = (-67.32, -66.62, 10.46, 10.70)                       # costa de La Guaira (zona de estudio)
TXT.update({
    "cv_rel": {"es": "Relieve (DEM GLO-30, sombreado)", "en": "Relief (GLO-30 DEM, hillshade)"},
    "cv_zona": {"es": "Zona de estudio (La Guaira)", "en": "Study area (La Guaira)"},
    "cv_vuelo": {"es": "vuelo", "en": "flight"}, "cv_mira": {"es": "mirada", "en": "look"},
    "cv_inc": {"es": "incidencia", "en": "incidence"},
    "cv_umbra": {"es": "Umbra (X) · spotlight", "en": "Umbra (X) · spotlight"},
    "cv_alos_asf": {"es": "ALOS-2 (L) · escenas en ASF (antes del sismo)", "en": "ALOS-2 (L) · ASF scenes (pre-event)"},
    "cv_planet": {"es": "Óptico (Planet SkySat), después", "en": "Optical (Planet SkySat), post-event"},
    "cv_vantor": {"es": "Óptico (Vantor/WorldView), antes y después", "en": "Optical (Vantor/WorldView), pre- and post-event"},
})
# familia → (etiqueta, color, estilo)
FAM = {"S1": ("Sentinel-1 (C)", OKABE_ITO[6], "-"), "NISAR": ("NISAR (L)", OKABE_ITO[3], "-"),
       "ALOS2": ("ALOS-2 (L) · UCSD", OKABE_ITO[1], "--"), "UMBRA": ("Umbra (X)", OKABE_ITO[5], "-")}
VANTOR_COL = "#7B3294"                                     # morado: resalta sobre el relieve gris / purple, stands out on grey relief
# Geometría de las DOS escenas Umbra usadas (STAC público de Umbra: view:azimuth = suelo→satélite, sat:orbit_state,
# sar:observation_direction, view:incidence_angle, squint). Rumbo de vuelo típico de la órbita a 10,6°N: DESC ≈ 192°, ASC ≈ 348°.
UMBRA_USADAS = [("a2612ca3-77b9-4975-a3dd-fcee90c80add", "2026-06-30-16-11-12_UMBRA-10", (311.28, "descending", "left", 48.44, 29.06)),
                ("8dda6068-d844-4732-b563-89e07eca85a8", "2026-07-02-03-52-47_UMBRA-10", (269.01, "ascending", "right", 26.78, 10.22))]


def geometria_umbra():
    out = []
    for task, col, resp in UMBRA_USADAS:
        try:
            import requests
            p_ = requests.get("https://umbra-open-data-catalog.s3.us-west-2.amazonaws.com/sar-data/tasks/Venezuela_Earthquake_Support/"
                              f"{task}/{col}/{col}.stac.v2.json", timeout=30).json()["properties"]
            az, orb, lado, inc, sq = (p_["view:azimuth"], p_["sat:orbit_state"], p_["sar:observation_direction"],
                                      p_["view:incidence_angle"], p_["umbra:squint_angle_degrees_off_broadside"])
        except Exception:
            az, orb, lado, inc, sq = resp
        out.append(dict(fecha=col[:10], vuelo=192.0 if orb == "descending" else 348.0, mira=(az + 180) % 360, inc=inc, sq=sq,
                        direc="DESC" if orb == "descending" else "ASC", lado=lado))
    return out


def huella(ruta, dec=12):
    """Polígono de los píxeles con dato (lectura submuestreada) en lon/lat / footprint of valid pixels."""
    with rasterio.open(ruta) as s:
        h, w = max(s.height // dec, 1), max(s.width // dec, 1)
        a = s.read(1, out_shape=(h, w), resampling=Resampling.nearest)
        tr = s.transform * s.transform.scale(s.width / w, s.height / h)
        m = np.isfinite(a) & (a != 0) if np.issubdtype(a.dtype, np.floating) else (a != (s.nodata or 0))
        polys = [shape(g) for g, v in shapes(m.astype("uint8"), mask=m, transform=tr) if v == 1]
        if not polys:
            return None
        g = gpd.GeoSeries([unary_union(polys).buffer(0)], crs=s.crs).to_crs(4326)
    return g.iloc[0].convex_hull          # huella de la escena (incluye mar sin dato) / scene footprint


def geometria(pref):
    """Heading, dirección de mirada (acimut, grados desde el N) e incidencia media a partir de los vectores suelo→satélite."""
    try:
        v = {}
        for k in "ENU":
            with rasterio.open(f"{pref}_los{k}.tif") as s:
                a = s.read(1, out_shape=(64, 64)).astype(float)
            v[k] = np.nanmean(np.where(np.isfinite(a) & (a != 0), a, np.nan))
        mira = (np.degrees(np.arctan2(-v["E"], -v["N"])) + 360) % 360          # desde el satélite hacia el suelo
        inc = float(np.degrees(np.arccos(np.clip(v["U"], -1, 1))))
        izquierda = "NISAR" in pref                                              # NISAR mira a la izquierda; S-1 y ALOS-2 a la derecha
        vuelo = (mira + (90 if izquierda else -90)) % 360
        return vuelo, mira, inc
    except Exception:
        return None


# ---------------------------------------------------------------- inventario de huellas
items = []
for fam, carpeta, patron in (("S1", "sentinel1", "S1_*_los_m.tif"), ("NISAR", "nisar", "NISAR_T*_los_m.tif"), ("ALOS2", "ucsd", "UCSD_ALOS2_*_los_m.tif")):
    for f in sorted(glob.glob(f"{RAIZ}/02_procesados/{carpeta}/{patron}")):
        pref = f[:-len("_los_m.tif")]
        nom = os.path.basename(pref)
        g = huella(f)
        if g is None:
            continue
        geo = geometria(pref)
        tr_ = re.search(r"_T(\d{3}[AD])", nom)
        direc = ("ASC" if tr_.group(1).endswith("A") else "DESC") if tr_ else (("ASC" if geo and geo[1] < 180 else "DESC") if geo else "?")   # S-1 (mira a la derecha): ASC mira al este
        fr_ = re.search(r"_F(\d{3})_", nom)
        etq = (tr_.group(1) if tr_ else direc) + (" F" + fr_.group(1) if fr_ else "")
        items.append(dict(fam=fam, nombre=nom, geom=g, direc=direc, etq=etq, geo=geo))
print(f"{len(items)} huellas / footprints:", [i["etq"] for i in items])
# ---- huellas adicionales (estilo tenue): ALOS-2 en ASF (escenas PRE), Planet SkySat (post) y Vantor (antes/después)
EXTRA = {}
try:
    import asf_search as asf
    r_ = asf.geo_search(dataset="ALOS-2", intersectsWith="POLYGON((-67.4 10.4,-66.6 10.4,-66.6 10.75,-67.4 10.75,-67.4 10.4))",
                        start="2025-01-01", end="2026-08-31")
    if len(r_):
        EXTRA["alos2_asf"] = gpd.GeoDataFrame({"fecha": [x.properties.get("startTime") for x in r_]}, geometry=[shape(x.geometry) for x in r_], crs=4326)
except Exception as e:
    print("   (ALOS-2 ASF no disponible / unavailable):", str(e)[:80])
try:
    import io, requests
    _u = "https://data.source.coop/planet/disasterdata/venezuela-earthquake-2026-06-24/post-event/items.parquet"
    EXTRA["planet"] = gpd.read_parquet(io.BytesIO(requests.get(_u, timeout=120).content)).to_crs(4326)
except Exception as e:
    print("   (Planet no disponible / unavailable):", str(e)[:80])
try:
    import json, requests
    _v = f"{TRAB}/vantor/vantor_huellas.geojson"
    if not os.path.exists(_v):
        base = "https://vantor-opendata.s3.amazonaws.com/events/Venezuela-Earthquake-Jun-2026/"
        col = requests.get(base + "collection.json", timeout=60).json()
        feats = []
        for l in col["links"]:
            if l["rel"] == "item":
                j = requests.get(l["href"], timeout=60).json()
                feats.append({"type": "Feature", "geometry": j["geometry"], "properties": {"id": j["id"], "fase": j["properties"].get("phase"),
                                                                                          "fecha": j["properties"]["datetime"][:10]}})
        os.makedirs(os.path.dirname(_v), exist_ok=True)
        json.dump({"type": "FeatureCollection", "features": feats}, open(_v, "w"))
    EXTRA["vantor"] = gpd.read_file(_v).to_crs(4326)
except Exception as e:
    print("   (Vantor no disponible / unavailable):", str(e)[:80])
print("Huellas adicionales / extra footprints:", {k: len(v) for k, v in EXTRA.items()})

if WIN is None:
    if items:
        b_ = unary_union([i["geom"] for i in items]).bounds
        WIN = (max(b_[0] - 0.15, -72.5), min(b_[2] + 0.15, -63.0), max(b_[1] - 0.15, 7.5), min(b_[3] + 0.15, 12.8))
    else:
        WIN = (-69.5, -65.5, 9.5, 11.5)
UMBRA = None
for r in (f"{TRAB}/umbra_inventario/umbra_huellas.geojson", "./umbra_inventario/umbra_huellas.geojson"):
    if os.path.exists(r):
        try:
            UMBRA = gpd.read_file(r).to_crs(4326); break
        except Exception:
            pass

# ---------------------------------------------------------------- relieve (sombreado del DEM de HyP3)
DEG = 0.003
nx, ny = int((WIN[1] - WIN[0]) / DEG), int((WIN[3] - WIN[2]) / DEG)
TRW = from_origin(WIN[0], WIN[3], DEG, DEG)
dem = np.full((ny, nx), np.nan, "float32")
for f in sorted(glob.glob(f"{RAIZ}/01_datos_crudos/sentinel1_hyp3/*/*_dem.tif")):
    tmp = np.full((ny, nx), np.nan, "float32")
    with rasterio.open(f) as s:
        reproject(rasterio.band(s, 1), tmp, src_transform=s.transform, src_crs=s.crs, src_nodata=s.nodata,
                  dst_transform=TRW, dst_crs="EPSG:4326", dst_nodata=np.nan, resampling=Resampling.average)
    dem = np.where(np.isfinite(dem), dem, tmp)
SOMBRA = None
if np.isfinite(dem).any():
    from matplotlib.colors import LightSource
    d = np.where(np.isfinite(dem) & (dem > 0), dem, 0.0)
    SOMBRA = LightSource(azdeg=315, altdeg=40).hillshade(d, vert_exag=0.02, dx=DEG * 111e3, dy=DEG * 111e3)
    SOMBRA = np.where(d > 0, SOMBRA, np.nan)

CTX = {}
g_ = f"{RAIZ}/01_datos_crudos/mapas_base/mapas_base.gpkg"
_NE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson"
for c in ("venezuela_estados", "fallas_activas_gem", "epicentros_usgs", "sitios_danio", "paises_sudamerica_ne50"):
    try:
        CTX[c] = gpd.read_file(g_, layer=c)
    except Exception:
        CTX[c] = None
CTX["zona_reclamacion"] = None
for _f in sorted(glob.glob(f"{RAIZ}/01_datos_crudos/mapas_base/zona_reclamacion_oficial.*")):     # polígono oficial, si existe
    try:
        CTX["zona_reclamacion"] = gpd.read_file(_f).to_crs(4326); break
    except Exception:
        pass
if CTX["zona_reclamacion"] is None:
    try:
        CTX["zona_reclamacion"] = gpd.read_file(g_, layer="zona_reclamacion_aprox2")     # la crea mapa_ubicacion.py (paso mapas_base)
    except Exception:
        print("   (zona en reclamación: ejecute mapas_base para crearla / run mapas_base to create it)")
if CTX.get("paises_sudamerica_ne50") is None:          # respaldo: el localizador nunca queda vacío / fallback so the locator is never empty
    try:
        _p = gpd.read_file(_NE); CTX["paises_sudamerica_ne50"] = _p[_p.intersects(box(-95, -60, -50, 20))]
    except Exception as e:
        print("[!] sin países para el localizador / no countries for the locator:", e)


def _flecha(ax, x, y, az, largo, **kw):
    dx, dy = largo * np.sin(np.radians(az)), largo * np.cos(np.radians(az))
    ax.annotate("", xy=(x + dx, y + dy), xytext=(x, y), arrowprops=dict(arrowstyle="-|>", mutation_scale=7, **kw))


def _fig(idioma):
    aplicar_estilo(7)
    asp = (WIN[1] - WIN[0]) * np.cos(np.radians((WIN[2] + WIN[3]) / 2)) / (WIN[3] - WIN[2])
    h_map = 168.0 / asp                                     # mm: mapa a todo el ancho (figura de suplemento)
    H = h_map + 76.0
    fig = plt.figure(figsize=(180 / 25.4, H / 25.4))
    b = fig.add_axes([9 / 180, 66 / H, 168 / 180, h_map / H])
    c = fig.add_axes([4 / 180, 2 / H, 172 / 180, 36 / H])
    a = b.inset_axes([0.735, 0.585, 0.26, 0.41])            # localizador sobre el mar, sin tapar la zona / locator over the sea
    a.set_zorder(20)                                      # por encima de los rótulos del mapa / above map labels

    # (a) ubicación
    a.set_facecolor("#dfe9f2")
    if CTX.get("paises_sudamerica_ne50") is not None:
        CTX["paises_sudamerica_ne50"].plot(ax=a, facecolor="#efefec", edgecolor="#8a8a8a", lw=0.3)
        p = CTX["paises_sudamerica_ne50"]; p[p.ADMIN == "Venezuela"].plot(ax=a, facecolor="#f6dcc0", edgecolor="#8a3a00", lw=0.5)
    if CTX.get("zona_reclamacion") is not None:               # Guayana Esequiba: rayada, como en el mapa de ubicación (Fig. 1)
        plt.rcParams["hatch.linewidth"] = 0.5
        CTX["zona_reclamacion"].plot(ax=a, facecolor="white", edgecolor="#8a3a00", hatch="//////", lw=0.5, zorder=3)
    a.add_patch(Rectangle((WIN[0], WIN[2]), WIN[1] - WIN[0], WIN[3] - WIN[2], fill=False, ec="k", lw=0.8))
    for nom, (x_, y_) in {"Venezuela": (-66, 7), "Colombia": (-73.5, 4), "Brasil" if idioma == "es" else "Brazil": (-61.5, 1),
                          "Guyana": (-57.4, 4.6), ("Mar Caribe" if idioma == "es" else "Caribbean Sea"): (-71, 13.3)}.items():
        a.text(x_, y_, nom, fontsize=5.5, ha="center", color="#8a3a00" if nom == "Venezuela" else "0.35",
               fontweight="bold" if nom == "Venezuela" else "normal")
    a.set_xlim(-80, -56); a.set_ylim(-2, 15); a.set_aspect(1 / np.cos(np.radians(7)))
    a.set_xticks([]); a.set_yticks([]); a.set_xlabel(""); a.set_ylabel("")
    a.text(0.03, 0.97, "(a)", transform=a.transAxes, fontsize=8, fontweight="bold", va="top")

    # (b) huellas sobre relieve
    b.set_facecolor("#dfe9f2")
    if SOMBRA is not None:
        b.imshow(SOMBRA, extent=[WIN[0], WIN[1], WIN[2], WIN[3]], cmap="gray", vmin=0, vmax=1, alpha=0.9, zorder=1, interpolation="bilinear")
    elif CTX.get("venezuela_estados") is not None:
        CTX["venezuela_estados"].plot(ax=b, facecolor="#efefec", edgecolor="none", zorder=1)
    contexto_mapa(b, CTX, sitios=False)
    vistos = set()
    # 01-dic: sin las huellas ALOS-2 de ASF (no se usan en el artículo; recargaban el mapa)
    if "planet" in EXTRA:
        EXTRA["planet"].plot(ax=b, facecolor="#CC79A7", edgecolor="#8e3f6f", lw=0.3, alpha=0.45, zorder=5)
    if "vantor" in EXTRA:
        EXTRA["vantor"].boundary.plot(ax=b, color=VANTOR_COL, lw=0.5, alpha=0.9, zorder=5)
    for it in items:
        lab, col, ls = FAM[it["fam"]]
        geoms = getattr(it["geom"], "geoms", [it["geom"]])
        for gg in geoms:
            x, y = gg.exterior.xy
            b.plot(x, y, color=col, lw=1.2 if it["direc"] == "ASC" else 1.2, ls=ls if it["direc"] == "ASC" else ":", zorder=5)
        cx, cy = it["geom"].representative_point().coords[0]
        if WIN[0] < cx < WIN[1] and WIN[2] < cy < WIN[3]:
            b.text(cx, cy, it["etq"], fontsize=5.2, color=col, ha="center", va="center", zorder=7,
                   bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.85))
    if UMBRA is not None:
        UMBRA.plot(ax=b, facecolor="#56B4E9", edgecolor="#0072B2", lw=0.4, alpha=0.7, zorder=6)
    b.add_patch(Rectangle((ZONA[0], ZONA[2]), ZONA[1] - ZONA[0], ZONA[3] - ZONA[2], fill=False, ec="#F0E442", lw=1.6, zorder=8))
    b.add_patch(Rectangle((ZONA[0], ZONA[2]), ZONA[1] - ZONA[0], ZONA[3] - ZONA[2], fill=False, ec="k", lw=0.4, zorder=8))
    import matplotlib.patheffects as _pe
    _halo = [_pe.withStroke(linewidth=2.2, foreground="white")]
    for nom, (x_, y_) in CIUDADES.items():                    # puntos de referencia / reference towns
        if WIN[0] < x_ < WIN[1] and WIN[2] < y_ < WIN[3]:
            b.plot(x_, y_, "s", ms=3.2, mfc="white", mec="k", mew=0.7, zorder=9)
            dy_ = -0.07 if nom in ("Caracas", "Valencia", "Maracay") else 0.07
            b.text(x_ + 0.05, y_ + dy_, nom, fontsize=6.2, ha="left", va="center", zorder=9, path_effects=_halo)
    if CTX.get("epicentros_usgs") is not None:                # rótulo de cada epicentro / label each epicentre
        for _, e in CTX["epicentros_usgs"].iterrows():
            _izq = "7.5" in str(e.get("magnitud", ""))              # el Mw 7,5 se rotula a la izquierda (no tapa la zona)
            b.text(e.geometry.x + (-0.08 if _izq else 0.07), e.geometry.y + (0.12 if _izq else 0.1),
                   str(e.get("magnitud", "")).replace(".", "," if idioma == "es" else "."), ha="right" if _izq else "left",
                   fontsize=6.8, fontweight="bold", zorder=9, path_effects=_halo)
    b.set_xlim(WIN[0], WIN[1]); b.set_ylim(WIN[2], WIN[3]); b.set_aspect(1 / np.cos(np.radians(10.5)))
    b.set_xlabel(T("longitud", idioma)); b.set_ylabel(T("latitud", idioma)); b.tick_params(labelsize=6, length=2.5)
    h = [Line2D([], [], color=FAM[k][1], lw=1.2, ls=FAM[k][2], label=FAM[k][0]) for k in FAM if any(i["fam"] == k for i in items)]
    h += [Line2D([], [], color="0.3", lw=1.2, ls="-", label="ASC"), Line2D([], [], color="0.3", lw=1.2, ls=":", label="DESC")]
    if UMBRA is not None:
        h.append(plt.Rectangle((0, 0), 1, 1, fc="#56B4E9", ec="#0072B2", label=T("cv_umbra", idioma)))

    if "planet" in EXTRA:
        h.append(plt.Rectangle((0, 0), 1, 1, fc="#CC79A7", ec="#8e3f6f", alpha=0.45, label=T("cv_planet", idioma)))
    if "vantor" in EXTRA:
        h.append(Line2D([], [], color=VANTOR_COL, lw=0.8, label=T("cv_vantor", idioma)))
    h += [Line2D([], [], ls="none", marker="s", ms=3.5, mfc="white", mec="k", label="Ciudad" if idioma == "es" else "Town"),
          Line2D([], [], ls="none", marker="*", ms=8, mfc="#F0E442", mec="k", label="Epicentro (USGS)" if idioma == "es" else "Epicentre (USGS)"),
          plt.Rectangle((0, 0), 1, 1, fc="none", ec="#F0E442", lw=1.6, label=T("cv_zona", idioma)),
          Line2D([], [], color="#B2182B", lw=0.8, ls="--", label=T("u_fallas", idioma) if "u_fallas" in TXT else "Faults (GEM)")]
    b.legend(handles=h, loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=4, fontsize=6.2, frameon=False)
    etiqueta_panel(b, "b", dx=-0.02, dy=1.01)

    # (c) geometría por sensor y dirección: una «rosa» por familia y dirección
    grupos = {}
    for it in items:
        if it["geo"]:
            grupos.setdefault((it["fam"], it["direc"]), it["geo"])
    for u_ in GEOM_UMBRA:                                         # las dos Umbra usadas / the two Umbra scenes used
        lado_ = {"left": "izq." if idioma == "es" else "left", "right": "der." if idioma == "es" else "right"}[u_["lado"]]
        grupos[("UMBRA", f"{u_['direc']} · {lado_}")] = (u_["vuelo"], u_["mira"], u_["inc"])
    c.set_xlim(0, 2 * len(grupos)); c.set_ylim(0, 3.0); c.set_aspect("equal"); c.axis("off")
    for k, ((fam, direc), (vuelo, mira, inc)) in enumerate(sorted(grupos.items())):
        x0, y0 = 1.0 + k * 2.0, 1.75
        col = FAM[fam][1]
        c.add_patch(plt.Circle((x0, y0), 0.75, fc="none", ec="0.8", lw=0.5))
        c.text(x0, y0 + 0.82, "N", fontsize=5, ha="center", color="0.5")
        _flecha(c, x0, y0, vuelo, 0.7, color=col, lw=1.4)
        _flecha(c, x0, y0, mira, 0.5, color="0.25", lw=0.8, ls="--")
        texto = FAM[fam][0].split(" ·")[0] + "\n" + direc + "\n" + T("cv_inc", idioma) + f" {inc:.0f}°"     # 3 líneas: no se montan
        c.text(x0, y0 - 0.88, texto, fontsize=5.4, va="top", ha="center", linespacing=1.1)
    c.text(2 * len(grupos) - 0.1, 2.8, "— " + T("cv_vuelo", idioma) + "    - - " + T("cv_mira", idioma), fontsize=5.8, color="0.25", ha="right")
    etiqueta_panel(c, "c", dx=0.0, dy=1.0)
    return fig


TXT.setdefault("u_fallas", {"es": "Fallas activas (GEM)", "en": "Active faults (GEM)"})
GEOM_UMBRA = geometria_umbra()
print("Umbra (panel c):", [(g["fecha"], g["direc"], g["lado"], round(g["mira"]), round(g["inc"], 1)) for g in GEOM_UMBRA])
for idioma in ("es", "en"):
    f = _fig(idioma)
    print(exportar(f, f"fig_cobertura_{idioma}", FIG, formatos=("pdf", "tiff", "png")))
    plt.close(f)
