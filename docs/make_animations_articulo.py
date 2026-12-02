# -*- coding: utf-8 -*-
"""
Animaciones del README a partir de los resultados del artículo / README animations from the paper results
  python docs/make_animations_articulo.py --raiz "<GUAIRA-SAR en Drive>" --local "<carpeta de alinear_local.py>"
  1) docs/img/franjas_nisar_animadas_{es,en}.gif : franjas de NISAR (banda L, 126D) recorriendo el ciclo de fase (romaO)
  2) docs/img/alineacion_umbra_animada_{es,en}.gif : la Umbra 27° se desliza de su posición original a la alineada (zona S4) sobre los
     contornos de edificios por clase de daño. Solo datos publicables (NISAR, Umbra CC BY 4.0, HOTOSM/EMS); sin Vantor (CC BY-NC).
"""
import argparse
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "src"))


def franjas(raiz, out, idi="es"):
    import rasterio
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from cmcrameri import cm
    from PIL import Image
    W = (-67.45, -66.45, 10.38, 10.66)
    f = f"{raiz}/02_procesados/nisar/NISAR_T126D_F083_20260622_20260704_los_iono_m.tif"
    with rasterio.open(f) as s:
        from rasterio.warp import transform_bounds
        b = transform_bounds("EPSG:4326", s.crs, W[0], W[2], W[1], W[3])
        w = rasterio.windows.from_bounds(*b, s.transform).round_offsets().round_lengths()
        a = s.read(1, window=w).astype(float)
        cf = f[:-len("_los_iono_m.tif")] + "_coh.tif"
        c = rasterio.open(cf).read(1, window=w).astype(float)
    a[(a == 0) | ~(c >= 0.3)] = np.nan
    a = (a - np.nanmedian(a)) * 1000
    fase0 = 4 * np.pi * a / 238.4                                   # λ = 23,84 cm → 119 mm por franja
    frames = []
    for k in range(24):
        fig, ax = plt.subplots(figsize=(7.2, 2.6), dpi=90)
        ax.set_facecolor("#dfe9f2")
        ax.imshow(np.angle(np.exp(1j * (fase0 - 2 * np.pi * k / 24))), cmap=cm.romaO, vmin=-np.pi, vmax=np.pi, interpolation="antialiased")
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_title("NISAR banda L · 126D · 22 jun → 4 jul 2026 · 1 franja = 119 mm en la línea de vista" if idi == "es" else
                     "NISAR L-band · 126D · 22 Jun → 4 Jul 2026 · 1 fringe = 119 mm in the line of sight", fontsize=8)
        fig.tight_layout(); fig.canvas.draw()
        frames.append(Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3]).convert("P", palette=Image.ADAPTIVE, colors=128))
        plt.close(fig)
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=90, loop=0, optimize=True)
    print(out, round(os.path.getsize(out) / 1e6, 2), "MB")


def alineacion(raiz, local, out, idi="es"):
    import json
    import geopandas as gpd
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image
    from pathlib import Path
    import alinear_local as A
    car = Path(local)
    A.LADO = 700
    D, tr, _ = A._datos(car, "S4")
    S = A._sitios(car); lat, lon = S["S4"]
    r, c = A._rc(tr, lat, lon); h = int(A.LADO / 2 / A.PX); n = 2 * h
    x0, y0 = tr * (c - h, r - h)
    alin = json.load(open(car / "alineacion_manual_local.json", encoding="utf-8"))["S4"][A.CAPAS["umbra2"][0]]
    dE, dN = alin["dE"], alin["dN"]
    from shapely.geometry import box
    ed = gpd.read_file(f"{raiz}/01_datos_crudos/danio_referencia/danio_referencia.gpkg", layer="edificios_danio",
                       bbox=(lon - 0.006, lat - 0.006, lon + 0.006, lat + 0.006)).to_crs(32619)
    ed = ed[ed.intersects(box(x0, y0 - n * A.PX, x0 + n * A.PX, y0))].explode(index_parts=False)
    ed = ed[[not (g.geom_type == "Polygon" and len(g.exterior.coords) == 7) for g in ed.geometry]]   # sin hexágonos de cuadrícula
    COL = {"destruido": "#D55E00", "dañado": "#E69F00", "sin_daño": "#56B4E9"}
    pasos = list(np.linspace(0, 1, 18)) + [1.0] * 10 + list(np.linspace(1, 0, 8)) + [0.0] * 4
    frames = []
    for t in pasos:
        e_, n_ = int(round(dE * t)), int(round(dN * t))
        img = A._ventana(D["umbra2"], r, c, h, e_, n_)[::2, ::2]
        fig, ax = plt.subplots(figsize=(4.6, 4.9), dpi=90)
        ax.imshow(img, cmap="gray", extent=(0, n * A.PX, n * A.PX, 0), interpolation="antialiased")
        for cl in ("sin_daño", "dañado", "destruido"):
            for g in ed[ed.clase == cl].geometry:
                for p_ in getattr(g, "geoms", [g]):
                    xx, yy = p_.exterior.xy
                    ax.plot(np.array(xx) - x0, y0 - np.array(yy), color=COL[cl], lw=0.6 if cl != "sin_daño" else 0.4)
        ax.set_xlim(0, n * A.PX); ax.set_ylim(n * A.PX, 0); ax.set_xticks([]); ax.set_yticks([])
        if idi == "es":
            estado = "ALINEADA" if t > 0.99 else ("sin alinear" if t < 0.01 else "alineando…")
            tit = f"Umbra banda X · 27° der. · zona S4 (700 m)\nΔE {e_:+d} m · ΔN {n_:+d} m · {estado}"
        else:
            estado = "ALIGNED" if t > 0.99 else ("unaligned" if t < 0.01 else "aligning…")
            tit = f"Umbra X-band · 27° right · zone S4 (700 m)\nΔE {e_:+d} m · ΔN {n_:+d} m · {estado}"
        ax.set_title(tit, fontsize=8.5)
        fig.tight_layout(); fig.canvas.draw()
        frames.append(Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3]).convert("P", palette=Image.ADAPTIVE, colors=128))
        plt.close(fig)
    frames[0].save(out, save_all=True, append_images=frames[1:], duration=110, loop=0, optimize=True)
    print(out, round(os.path.getsize(out) / 1e6, 2), "MB")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--raiz", required=True)
    ap.add_argument("--local", required=True)
    a = ap.parse_args()
    for idi in ("es", "en"):
        franjas(a.raiz, os.path.join(AQUI, "img", f"franjas_nisar_animadas_{idi}.gif"), idi)
        alineacion(a.raiz, a.local, os.path.join(AQUI, "img", f"alineacion_umbra_animada_{idi}.gif"), idi)
