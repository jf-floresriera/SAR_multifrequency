# -*- coding: utf-8 -*-
"""
ALINEACIÓN UMBRA ↔ ÓPTICO EN LA PC (sin Colab ni Drive) / Umbra ↔ optical alignment on a local PC.

Lee por internet SOLO un recorte (~17 km², 1 m/píxel) de las 4 imágenes públicas de la lámina y abre ventanas interactivas:
  python alinear_local.py descargar            → baja los recortes (una vez; ~5–15 min)
  python alinear_local.py elegir               → mapa: clic donde quiera la 5.ª zona (S5b) y tecla g para guardarla
  python alinear_local.py alinear S2           → «elija la mejor de 9» para Umbra 1 y luego Umbra 2 del sitio S2
  python alinear_local.py revisar              → lámina de verificación (antes | después | U1 | U2 | verificación) de todos los sitios

Salida: <carpeta>/alineacion_manual_local.json, MISMO formato que GUAIRA-SAR/05_documentacion/alineacion_manual.json
(sitio → url de la Umbra → dE, dN en m, variante «sin»). Se fusiona en Drive con la celda de docs/notas_procesamiento.md (30-nov).
Si copia el alineacion_manual.json de Drive a <carpeta>, se usa como punto de partida.
Licencias: Vantor CC BY-NC (no subir a GitHub); Umbra CC BY 4.0. La carpeta de trabajo queda FUERA del repositorio.
Dependencias: rasterio, pyproj, numpy, scipy, matplotlib (TkAgg).
"""
import json
import os
import sys
import argparse
import datetime
from pathlib import Path

import numpy as np

for _s in (sys.stdout, sys.stderr):              # consola de Windows (cp1252) no imprime → ✓ ² / Windows console encoding
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

UMBRA ="https://umbra-open-data-catalog.s3.us-west-2.amazonaws.com/sar-data/tasks/Venezuela_Earthquake_Support/"
VANTOR = "https://vantor-opendata.s3.amazonaws.com/events/Venezuela-Earthquake-Jun-2026/"
CAPAS = {   # nombre: (url, tipo, etiqueta)
    "antes":   (VANTOR + "B160001100FF4510.tif", "rgb", "Vantor 2026-03-21 (antes)"),
    "despues": (VANTOR + "B140001100B5CA10.tif", "rgb", "Vantor 2026-06-29 (después)"),
    "umbra1":  (UMBRA + "a2612ca3-77b9-4975-a3dd-fcee90c80add/2026-06-30-16-11-12_UMBRA-10/2026-06-30-16-11-12_UMBRA-10_GEC.tif",
                "sar", "Umbra 1 · 2026-06-30 · 48° izq."),
    "umbra2":  (UMBRA + "8dda6068-d844-4732-b563-89e07eca85a8/2026-07-02-03-52-47_UMBRA-10/2026-07-02-03-52-47_UMBRA-10_GEC.tif",
                "sar", "Umbra 2 · 2026-07-02 · 27° der."),
}
CAJA = (-67.040, 10.595, -66.990, 10.624)        # lon0, lat0, lon1, lat1 (~5,5 × 3,2 km alrededor de S1–S4)
PX = 1.0                                         # m/píxel
SITIOS0 = {"S1": (10.60885351328413, -67.00818166155588), "S2": (10.609190965797584, -67.01395374731963),
           "S3": (10.61108914244013, -67.01964005434039), "S4": (10.607514241123532, -67.02383502917355)}
LADO, MARGEN = 700, 300                          # ventana del sitio y búsqueda máxima (m)


def _rejilla():
    from pyproj import Transformer
    from rasterio.transform import from_origin
    t = Transformer.from_crs(4326, 32619, always_xy=True)
    x0, y0 = t.transform(CAJA[0], CAJA[1]); x1, y1 = t.transform(CAJA[2], CAJA[3])
    x0, y1 = np.floor(x0), np.ceil(y1)
    w, h = int(np.ceil((x1 - x0) / PX)), int(np.ceil((y1 - y0) / PX))
    return from_origin(x0, y1, PX, PX), w, h


def descargar(car):
    import rasterio
    from rasterio.vrt import WarpedVRT
    from rasterio.enums import Resampling
    tr, w, h = _rejilla()
    print(f"Rejilla UTM 19N {w} × {h} px a {PX:g} m ({w * h * PX * PX / 1e6:.1f} km²) → {car}")
    for nombre, (url, tipo, lab) in CAPAS.items():
        dst = car / f"{nombre}.tif"
        if dst.exists():
            print(f"  ✓ {nombre} ya existe / exists"); continue
        print(f"  ↓ {lab}", flush=True)
        import time
        from rasterio.windows import Window
        parte = car / f"{nombre}.parte.tif"                 # se renombra al terminar: un corte no deja un archivo «completo» falso
        t0 = time.time()
        with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif,.tiff",
                          GDAL_HTTP_MULTIRANGE="YES", GDAL_HTTP_MERGE_CONSECUTIVE_RANGES="YES", GDAL_CACHEMAX=512):
            with rasterio.open(url) as s, WarpedVRT(s, crs="EPSG:32619", transform=tr, width=w, height=h,
                                                    resampling=Resampling.bilinear) as v:
                bandas = [b for b in ([1, 2, 3] if tipo == "rgb" else [1]) if b <= v.count]
                perfil = dict(driver="GTiff", width=w, height=h, count=len(bandas), dtype=v.dtypes[0], crs="EPSG:32619",
                              transform=tr, compress="deflate", tiled=True)
                with rasterio.open(parte, "w", **perfil) as d:
                    franja = 256
                    for r0 in range(0, h, franja):                 # por franjas, con porcentaje / in strips, with progress
                        win = Window(0, r0, w, min(franja, h - r0))
                        d.write(v.read(bandas, window=win), window=win)
                        p = min(100, 100 * (r0 + franja) / h); seg = time.time() - t0
                        falta = seg / max(p, 1e-6) * (100 - p)
                        print(f"\r    {p:5.1f} %  · {seg / 60:4.1f} min · faltan ~{falta / 60:4.1f} min   ", end="", flush=True)
        print()
        os.replace(parte, dst)
        print(f"    ✓ guardado / saved {dst.name} ({dst.stat().st_size / 1e6:.0f} MB) en {(time.time() - t0) / 60:.1f} min")
    print("Listo / done. Siguiente: python alinear_local.py elegir   (o alinear S1)")


def _cargar(car):
    import rasterio
    D = {}
    for nombre, (_, tipo, _) in CAPAS.items():
        with rasterio.open(car / f"{nombre}.tif") as s:
            a = s.read().astype("float32"); tr = s.transform
        if tipo == "rgb":
            v = a[a > 0]
            lo, hi = np.percentile(v, (2, 98)) if v.size else (0, 1)
            D[nombre] = np.clip((np.moveaxis(a, 0, -1) - lo) / max(hi - lo, 1e-6), 0, 1)
        else:
            x = np.where(a[0] > 0, 10 * np.log10(np.maximum(a[0], 1e-6)), np.nan)
            lo, hi = np.nanpercentile(x, (2, 98))
            D[nombre] = np.nan_to_num(np.clip((x - lo) / max(hi - lo, 1e-6), 0, 1))
    D["gris"] = D["despues"].mean(-1)
    return D, tr


def _sitios(car):
    f = car / "sitios_local.json"
    s = {k: list(v) for k, v in SITIOS0.items()}
    if f.exists():
        s.update(json.load(open(f, encoding="utf-8")))
    return s


def _rc(tr, lat, lon):
    from pyproj import Transformer
    x, y = Transformer.from_crs(4326, 32619, always_xy=True).transform(lon, lat)
    c, r = ~tr * (x, y)
    return int(round(r)), int(round(c))


def _json(car):
    f = car / "alineacion_manual_local.json"
    todo = json.load(open(f, encoding="utf-8")) if f.exists() else {}
    base = car / "alineacion_manual.json"                     # copia opcional de Drive → punto de partida
    previo = json.load(open(base, encoding="utf-8")) if base.exists() else {}
    return f, todo, previo


def _ventana(a, r, c, h, dE=0, dN=0):
    dx, dy = int(round(dE / PX)), int(round(-dN / PX))
    r0, c0 = r - h + dy, c - h + dx
    if r0 < 0 or c0 < 0 or r0 + 2 * h > a.shape[0] or c0 + 2 * h > a.shape[1]:
        out = np.zeros((2 * h, 2 * h) + a.shape[2:], a.dtype)
        rr0, cc0 = max(r0, 0), max(c0, 0)
        rr1, cc1 = min(r0 + 2 * h, a.shape[0]), min(c0 + 2 * h, a.shape[1])
        if rr1 > rr0 and cc1 > cc0:
            out[rr0 - r0:rr1 - r0, cc0 - c0:cc1 - c0] = a[rr0:rr1, cc0:cc1]
        return out
    return a[r0:r0 + 2 * h, c0:c0 + 2 * h]


def _auto(D, k, r, c, h, ini=(0, 0), radio=MARGEN, ds=4):
    """Punto de partida automático: correlación de BORDES (óptico vs SAR) por FFT en ±radio m alrededor de `ini`."""
    from scipy.ndimage import gaussian_filter, sobel
    from scipy.signal import fftconvolve

    def bordes(a):
        g = gaussian_filter(a, 1.0); m = np.hypot(sobel(g, 0), sobel(g, 1)); return (m - m.mean()) / (m.std() + 1e-9)
    R = int(radio / PX)
    o = _ventana(D["gris"], r, c, h)[::ds, ::ds]
    s = _ventana(D[k], r, c, h + R, *ini)[::ds, ::ds]
    T, I = bordes(o), bordes(s)
    cc = fftconvolve(I, T[::-1, ::-1], mode="valid")
    en = np.sqrt(np.maximum(fftconvolve(I ** 2, np.ones_like(T), mode="valid"), 1e-9))
    cc = cc / en
    iy, ix = np.unravel_index(np.argmax(cc), cc.shape)
    Rd = (cc.shape[0] - 1) // 2
    dE = ini[0] + (ix - Rd) * ds * PX; dN = ini[1] - (iy - Rd) * ds * PX
    return int(round(dE / 5) * 5), int(round(dN / 5) * 5)


def alinear(car, sitio, solo=None):
    import matplotlib
    matplotlib.use("TkAgg")
    import matplotlib.pyplot as plt
    D, tr = _cargar(car)
    S = _sitios(car)
    if sitio not in S:
        sys.exit(f"Sitio {sitio} no existe. Disponibles: {list(S)}")
    lat, lon = S[sitio]; r, c = _rc(tr, lat, lon); h = int(LADO / 2 / PX)
    f, todo, previo = _json(car)
    pend = [k for k in ("umbra1", "umbra2") if solo in (None, k)]
    for k in pend:
        url = CAPAS[k][0]
        v0 = (todo.get(sitio, {}) or {}).get(url) or (previo.get(sitio, {}) or {}).get(url)
        if not v0:                                            # heredar de otro sitio (misma escena) o automático
            otros = [d[url] for d in list(todo.values()) + list(previo.values()) if isinstance(d, dict) and url in d]
            ini = (int(otros[0]["dE"]), int(otros[0]["dN"])) if otros else (0, 0)
            print(f"{sitio} · {k}: buscando punto de partida automático… / auto start…", flush=True)
            v0 = dict(zip(("dE", "dN"), _auto(D, k, r, c, h, ini)))
        st = dict(c=[int(v0["dE"]), int(v0["dN"])], paso=40, listo=False)
        fig, axs = plt.subplots(3, 3, figsize=(12, 12.6))
        fig.canvas.manager.set_window_title(f"{sitio} · {CAPAS[k][2]}")

        def opciones():
            p = st["paso"]; e0, n0 = st["c"]
            return [(e0 + (j - 1) * p, n0 + (1 - i) * p) for i in range(3) for j in range(3)]

        def dibujar():
            for idx, (ax, (dE, dN)) in enumerate(zip(axs.ravel(), opciones()), start=1):
                ax.clear()
                sar = _ventana(D[k], r, c, h, dE, dN)[::2, ::2]; og = _ventana(D["gris"], r, c, h)[::2, ::2]
                ax.imshow(np.dstack([sar, og, sar])); ax.set_xticks([]); ax.set_yticks([])
                ax.set_title(f"{idx}   ΔE {dE} · ΔN {dN} m", fontsize=11, color="#0072B2" if idx == 5 else "k",
                             fontweight="bold" if idx == 5 else "normal")
            fig.suptitle(f"{sitio} · {CAPAS[k][2]} · paso {st['paso']} m\n"
                         "Clic (o tecla 1–9) en la MÁS GRIS/BLANCA · centro (5) → paso ÷2 · +/− cambia paso · "
                         "a = automático · g = GUARDAR y seguir · q = salir sin guardar", fontsize=10)
            fig.canvas.draw_idle()

        def elegir(i):
            dE, dN = opciones()[i - 1]
            if i == 5:
                st["paso"] = max(5, st["paso"] // 2)
            st["c"] = [int(dE), int(dN)]; dibujar()

        def tecla(ev):
            if ev.key in list("123456789"):
                elegir(int(ev.key))
            elif ev.key in ("+", "="):
                st["paso"] = min(160, st["paso"] * 2); dibujar()
            elif ev.key == "-":
                st["paso"] = max(5, st["paso"] // 2); dibujar()
            elif ev.key == "a":
                st["c"] = list(_auto(D, k, r, c, h, tuple(st["c"]), radio=100, ds=2)); dibujar()
            elif ev.key == "g":
                st["listo"] = True; plt.close(fig)
            elif ev.key == "q":
                plt.close(fig)

        def clic(ev):
            if ev.inaxes in list(axs.ravel()):
                elegir(list(axs.ravel()).index(ev.inaxes) + 1)

        fig.canvas.mpl_connect("key_press_event", tecla); fig.canvas.mpl_connect("button_press_event", clic)
        dibujar(); plt.tight_layout(rect=(0, 0, 1, 0.95)); plt.show()
        if st["listo"]:
            todo.setdefault(sitio, {})[url] = dict(dE=st["c"][0], dN=st["c"][1], variante="sin", origen="manual-local",
                                                   fecha=datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), lat=lat, lon=lon)
            json.dump(todo, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print(f"✅ {sitio} · {k}: ΔE {st['c'][0]} ΔN {st['c'][1]} m → {f.name}")
        else:
            print(f"✗ {sitio} · {k}: sin guardar / not saved")


def elegir_sitio(car):
    import matplotlib
    matplotlib.use("TkAgg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    from pyproj import Transformer
    D, tr = _cargar(car); S = _sitios(car); ds = 3
    inv = Transformer.from_crs(32619, 4326, always_xy=True)
    st = dict(rc=None)
    fig, ax = plt.subplots(figsize=(15, 9))
    fig.canvas.manager.set_window_title("Elegir la 5.ª zona (S5b)")

    def dibujar():
        ax.clear(); ax.imshow(D["despues"][::ds, ::ds]); ax.set_xticks([]); ax.set_yticks([])
        for n_, (la, lo) in S.items():
            r, c = _rc(tr, la, lo)
            ax.add_patch(Rectangle(((c - LADO / 2) / ds, (r - LADO / 2) / ds), LADO / ds, LADO / ds, fill=False, ec="yellow", lw=1.5))
            ax.text((c - LADO / 2) / ds, (r - LADO / 2) / ds - 5, n_, color="yellow", fontsize=12, fontweight="bold")
        if st["rc"]:
            r, c = st["rc"]
            ax.add_patch(Rectangle(((c - LADO / 2) / ds, (r - LADO / 2) / ds), LADO / ds, LADO / ds, fill=False, ec="cyan", lw=2))
        ax.set_title("Vantor 29-jun · cuadros amarillos = sitios de 700 m · CLIC donde quiera la 5.ª zona (cian) · g = guardar como S5b · q = salir",
                     fontsize=10)
        fig.canvas.draw_idle()

    def clic(ev):
        if ev.inaxes is ax and ev.xdata is not None:
            st["rc"] = (int(ev.ydata * ds), int(ev.xdata * ds)); dibujar()

    def tecla(ev):
        if ev.key == "g" and st["rc"]:
            r, c = st["rc"]; x, y = tr * (c, r); lo, la = inv.transform(x, y)
            f = car / "sitios_local.json"
            extra = json.load(open(f, encoding="utf-8")) if f.exists() else {}
            extra["S5b"] = [round(la, 7), round(lo, 7)]
            json.dump(extra, open(f, "w", encoding="utf-8"), indent=1)
            print(f"✅ S5b guardado: lat {la:.6f}, lon {lo:.6f} → {f.name}. Siguiente: python alinear_local.py alinear S5b")
            plt.close(fig)
        elif ev.key == "q":
            plt.close(fig)

    fig.canvas.mpl_connect("button_press_event", clic); fig.canvas.mpl_connect("key_press_event", tecla)
    dibujar(); plt.tight_layout(); plt.show()


def revisar(car):
    import matplotlib
    matplotlib.use("TkAgg")
    import matplotlib.pyplot as plt
    D, tr = _cargar(car); S = _sitios(car); f, todo, previo = _json(car)
    h = int(LADO / 2 / PX)
    fig, axs = plt.subplots(len(S), 6, figsize=(18, 3.1 * len(S)), squeeze=False)
    cols = ["Antes", "Después", "Umbra 1 (48° izq.)", "Umbra 2 (27° der.)", "Verificación U1", "Verificación U2"]
    for i, (n_, (la, lo)) in enumerate(S.items()):
        r, c = _rc(tr, la, lo); og = _ventana(D["gris"], r, c, h)[::2, ::2]
        al = {k: ((todo.get(n_, {}) or {}).get(CAPAS[k][0]) or (previo.get(n_, {}) or {}).get(CAPAS[k][0]) or {}) for k in ("umbra1", "umbra2")}
        us = {k: _ventana(D[k], r, c, h, al[k].get("dE", 0), al[k].get("dN", 0))[::2, ::2] for k in al}
        imgs = [_ventana(D["antes"], r, c, h)[::2, ::2], _ventana(D["despues"], r, c, h)[::2, ::2], us["umbra1"], us["umbra2"],
                np.dstack([us["umbra1"], og, us["umbra1"]]), np.dstack([us["umbra2"], og, us["umbra2"]])]
        for j, (ax, im) in enumerate(zip(axs[i], imgs)):
            ax.imshow(im, cmap="gray" if im.ndim == 2 else None); ax.set_xticks([]); ax.set_yticks([])
            if i == 0:
                ax.set_title(cols[j], fontsize=10)
        txt = " · ".join(f"U{k[-1]} ΔE {al[k].get('dE', '—')} ΔN {al[k].get('dN', '—')}" for k in al)
        axs[i, 0].set_ylabel(f"{n_}\n{txt}", fontsize=8)
    plt.tight_layout()
    out = car / "revision_alineacion.png"
    fig.savefig(out, dpi=110)
    print(f"Guardado / saved: {out}")
    plt.show()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("accion", choices=["descargar", "elegir", "alinear", "revisar"])
    ap.add_argument("sitio", nargs="?", help="S1…S4 o S5b (para alinear)")
    ap.add_argument("--umbra", choices=["umbra1", "umbra2"], help="alinear solo una Umbra")
    ap.add_argument("--carpeta", default=str(Path.home() / "guaira_local"))
    a = ap.parse_args()
    car = Path(a.carpeta); car.mkdir(parents=True, exist_ok=True)
    if a.accion == "descargar":
        descargar(car)
    elif a.accion == "elegir":
        elegir_sitio(car)
    elif a.accion == "alinear":
        if not a.sitio:
            sys.exit("Indique el sitio, p. ej.: python alinear_local.py alinear S2")
        alinear(car, a.sitio, a.umbra)
    else:
        revisar(car)
