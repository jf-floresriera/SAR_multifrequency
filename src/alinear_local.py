# -*- coding: utf-8 -*-
"""
ALINEACIÓN UMBRA ↔ ÓPTICO EN LA PC (sin Colab ni Drive) / Umbra ↔ optical alignment on a local PC.

Lee por internet SOLO un recorte (~17 km², 1 m/píxel) de las 4 imágenes públicas de la lámina y abre ventanas interactivas:
  python alinear_local.py descargar            → baja los recortes (una vez; ~5–15 min)
  python alinear_local.py descargar_alta [S1]  → recorte a 0,35 m solo alrededor de cada zona (o de una), en <carpeta>/alta/<SITIO>
  python alinear_local.py elegir               → mapa: clic donde quiera la 5.ª zona (S5b) y tecla g para guardarla
  python alinear_local.py elegir AERO          → igual, pero la guarda con otro nombre (se pueden agregar varias zonas)
  python alinear_local.py ajustar S2           → RECOMENDADO: arrastrar el radar con el mouse sobre el óptico (antes, después y SAR a la vista)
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


def descargar(car, rejilla=None, px=None, final=True):
    import rasterio
    from rasterio.vrt import WarpedVRT
    from rasterio.enums import Resampling
    tr, w, h = rejilla or _rejilla()
    px = px or PX
    car.mkdir(parents=True, exist_ok=True)
    print(f"Rejilla UTM 19N {w} × {h} px a {px:g} m ({w * h * px * px / 1e6:.2f} km²) → {car}")
    for nombre, (url, tipo, lab) in CAPAS.items():
        dst = car / f"{nombre}.tif"
        if dst.exists():
            print(f"  ✓ {nombre} ya existe / exists"); continue
        print(f"  ↓ {lab}", flush=True)
        import time
        from rasterio.windows import Window
        parte = car / f"{nombre}.parte.tif"                 # se renombra al terminar: un corte no deja un archivo «completo» falso
        t0 = time.time()
        if px < 1:                                          # alta resolución: bajar el trozo original y reproyectar en la PC
            try:
                _bajar_y_reproyectar(url, tipo, tr, w, h, parte, t0)
            except RuntimeError as e:                       # sin cobertura: archivo vacío para que la zona siga usable
                print(f"    ⚠️ {e} → se deja vacío / left empty")
                with rasterio.open(parte, "w", driver="GTiff", width=w, height=h, count=3 if tipo == "rgb" else 1, dtype="uint8",
                                   crs="EPSG:32619", transform=tr, compress="deflate", tiled=True) as d:
                    pass
            os.replace(parte, dst)
            print(f"\n    ✓ guardado / saved {dst.name} ({dst.stat().st_size / 1e6:.0f} MB) en {(time.time() - t0) / 60:.1f} min")
            continue
        with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif,.tiff",
                          GDAL_HTTP_MULTIRANGE="YES", GDAL_HTTP_MERGE_CONSECUTIVE_RANGES="YES", GDAL_CACHEMAX=512,
                          GDAL_HTTP_MAX_RETRY=5, GDAL_HTTP_RETRY_DELAY=3):
            with rasterio.open(url) as s, WarpedVRT(s, crs="EPSG:32619", transform=tr, width=w, height=h,
                                                    resampling=Resampling.bilinear) as v:
                bandas = [b for b in ([1, 2, 3] if tipo == "rgb" else [1]) if b <= v.count]
                perfil = dict(driver="GTiff", width=w, height=h, count=len(bandas), dtype=v.dtypes[0], crs="EPSG:32619",
                              transform=tr, compress="deflate", tiled=True)
                with rasterio.open(parte, "w", **perfil) as d:
                    franja = 256
                    for r0 in range(0, h, franja):                 # por franjas, con porcentaje / in strips, with progress
                        win = Window(0, r0, w, min(franja, h - r0))
                        for intento in range(5):                   # fallos pasajeros de red / transient network errors
                            try:
                                d.write(v.read(bandas, window=win), window=win); break
                            except Exception as e:
                                if intento == 4:
                                    raise
                                print(f"\n    ⚠️ reintento {intento + 1}/4 ({str(e)[:60]})", flush=True); time.sleep(5 * (intento + 1))
                        p = min(100, 100 * (r0 + franja) / h); seg = time.time() - t0
                        falta = seg / max(p, 1e-6) * (100 - p)
                        print(f"\r    {p:5.1f} %  · {seg / 60:4.1f} min · faltan ~{falta / 60:4.1f} min   ", end="", flush=True)
        print()
        os.replace(parte, dst)
        print(f"    ✓ guardado / saved {dst.name} ({dst.stat().st_size / 1e6:.0f} MB) en {(time.time() - t0) / 60:.1f} min")
    if final:
        print("Listo / done. Siguiente: python alinear_local.py elegir   (o alinear S1)")


def _bajar_y_reproyectar(url, tipo, tr, w, h, parte, t0):
    """Lee por internet SOLO el trozo de la imagen original que cubre la rejilla, en franjas alineadas a los bloques (512 px) y
    con reintentos, y lo reproyecta en la PC (bilineal). Evita el WarpedVRT remoto, que falla con muchos bloques a la vez."""
    import time
    import rasterio
    from rasterio.enums import Resampling
    from rasterio.warp import reproject, transform_bounds
    from rasterio.windows import Window, from_bounds
    bx0, by1 = tr * (0, 0); bx1, by0 = tr * (w, h)
    with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR", CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif,.tiff",
                      GDAL_HTTP_MAX_RETRY=5, GDAL_HTTP_RETRY_DELAY=3, GDAL_CACHEMAX=256):
        with rasterio.open(url) as s:
            b = transform_bounds("EPSG:32619", s.crs, bx0, by0, bx1, by1, densify_pts=21)
            esq = [~s.transform * (x, y) for x in (b[0], b[2]) for y in (b[1], b[3])]   # vale también «sur arriba» (Umbra 27°)
            cs, rs = [e[0] for e in esq], [e[1] for e in esq]
            c0 = max(int(np.floor(min(cs))) - 16, 0); r0 = max(int(np.floor(min(rs))) - 16, 0)
            c1 = min(int(np.ceil(max(cs))) + 16, s.width); r1 = min(int(np.ceil(max(rs))) + 16, s.height)
            if c1 <= c0 or r1 <= r0:
                raise RuntimeError("la imagen no cubre esta zona / image does not cover this zone")
            bandas = [k for k in ([1, 2, 3] if tipo == "rgb" else [1]) if k <= s.count]
            src = np.zeros((len(bandas), r1 - r0, c1 - c0), s.dtypes[0])
            blo = s.block_shapes[0][0]
            filas = list(range(r0 - r0 % blo, r1, blo))
            for i, f0 in enumerate(filas):
                a0, a1 = max(f0, r0), min(f0 + blo, r1)
                for intento in range(6):
                    try:
                        src[:, a0 - r0:a1 - r0] = s.read(bandas, window=Window(c0, a0, c1 - c0, a1 - a0)); break
                    except Exception as e:
                        if intento == 5:
                            raise
                        print(f"\n    ⚠️ reintento {intento + 1}/5 ({str(e)[:60]})", flush=True); time.sleep(4 * (intento + 1))
                p = 100 * (i + 1) / len(filas); seg = time.time() - t0
                print(f"\r    {p:5.1f} %  · {seg / 60:4.1f} min · faltan ~{seg / p * (100 - p) / 60:4.1f} min   ", end="", flush=True)
            src_tr = s.window_transform(Window(c0, r0, c1 - c0, r1 - r0)); src_crs = s.crs; dt = s.dtypes[0]
    out = np.zeros((len(bandas), h, w), dt)
    reproject(src, out, src_transform=src_tr, src_crs=src_crs, dst_transform=tr, dst_crs="EPSG:32619",
              resampling=Resampling.bilinear, src_nodata=0, dst_nodata=0)
    with rasterio.open(parte, "w", driver="GTiff", width=w, height=h, count=len(bandas), dtype=dt, crs="EPSG:32619",
                       transform=tr, compress="deflate", tiled=True) as d:
        d.write(out)


PX_ALTA = 0.35                                   # m/píxel de la versión en alta resolución (Vantor 0,42–0,48 m; Umbra 0,31 m)


def descargar_alta(car, sitios=None):
    """Recorte en ALTA resolución (0,35 m) SOLO alrededor de cada zona: ventana LADO + margen de búsqueda a cada lado.
    Queda en <carpeta>/alta/<SITIO>/ con los mismos nombres; ajustar y estadisticas_local lo usan si existe."""
    from pyproj import Transformer
    from rasterio.transform import from_origin
    S = _sitios(car)
    sel = [s for s in (sitios or S) if s in S]
    lado = max(LADO, 700) + 2 * MARGEN
    n = int(np.ceil(lado / PX_ALTA))
    t = Transformer.from_crs(4326, 32619, always_xy=True)
    print(f"Alta resolución: {len(sel)} zonas · {lado:.0f} m de lado ({LADO:.0f} m + {MARGEN} m de margen) · {PX_ALTA} m/píxel")
    for i, s in enumerate(sel, 1):
        lat, lon = S[s]
        cx, cy = t.transform(lon, lat)
        print(f"\n[{i}/{len(sel)}] {s}  (lat {lat:.6f}, lon {lon:.6f})")
        descargar(car / "alta" / s, (from_origin(cx - lado / 2, cy + lado / 2, PX_ALTA, PX_ALTA), n, n), PX_ALTA, final=False)
    print("\nListo / done. Siguiente: python alinear_local.py ajustar <SITIO> --carpeta", car)


def _datos(car, sitio):
    """Imágenes para un sitio: la versión de ALTA resolución si está completa, si no la de 1 m. Ajusta PX global."""
    global PX
    alta = car / "alta" / sitio
    if all((alta / f"{k}.tif").exists() for k in CAPAS):
        PX = PX_ALTA; print(f"{sitio}: alta resolución {PX_ALTA} m/píxel ({alta})")
        return _cargar(alta) + (alta,)
    PX = 1.0; print(f"{sitio}: resolución 1 m/píxel (para más detalle: python alinear_local.py descargar_alta {sitio})")
    return _cargar(car) + (car,)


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


def elegir_sitio(car, nombre="S5b"):
    import matplotlib
    matplotlib.use("TkAgg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    from pyproj import Transformer
    D, tr = _cargar(car); S = _sitios(car); ds = 3
    inv = Transformer.from_crs(32619, 4326, always_xy=True)
    st = dict(rc=None)
    fig, ax = plt.subplots(figsize=(15, 9))
    fig.canvas.manager.set_window_title(f"Elegir zona ({nombre})")

    def dibujar():
        ax.clear(); ax.imshow(D["despues"][::ds, ::ds]); ax.set_xticks([]); ax.set_yticks([])
        for n_, (la, lo) in S.items():
            r, c = _rc(tr, la, lo)
            ax.add_patch(Rectangle(((c - LADO / 2) / ds, (r - LADO / 2) / ds), LADO / ds, LADO / ds, fill=False, ec="yellow", lw=1.5))
            ax.text((c - LADO / 2) / ds, (r - LADO / 2) / ds - 5, n_, color="yellow", fontsize=12, fontweight="bold")
        if st["rc"]:
            r, c = st["rc"]
            ax.add_patch(Rectangle(((c - LADO / 2) / ds, (r - LADO / 2) / ds), LADO / ds, LADO / ds, fill=False, ec="cyan", lw=2))
        ax.set_title(f"Vantor 29-jun · cuadros amarillos = sitios de 700 m · CLIC donde quiera la 5.ª zona (cian) · g = guardar como {nombre} · q = salir",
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
            extra[nombre] = [round(la, 7), round(lo, 7)]
            json.dump(extra, open(f, "w", encoding="utf-8"), indent=1)
            print(f"✅ {nombre} guardado: lat {la:.6f}, lon {lo:.6f} → {f.name}. Siguiente: python alinear_local.py alinear {nombre}")
            plt.close(fig)
        elif ev.key == "q":
            plt.close(fig)

    fig.canvas.mpl_connect("button_press_event", clic); fig.canvas.mpl_connect("key_press_event", tecla)
    dibujar(); plt.tight_layout(); plt.show()


def _inicio(D, todo, previo, sitio, k, r, c, h):
    """Desfase de partida: el guardado del sitio → el de otro sitio con la misma escena → automático por bordes."""
    url = CAPAS[k][0]
    v0 = (todo.get(sitio, {}) or {}).get(url) or (previo.get(sitio, {}) or {}).get(url)
    if v0:
        return [int(v0["dE"]), int(v0["dN"])], "guardado / saved"
    otros = [d[url] for d in list(todo.values()) + list(previo.values()) if isinstance(d, dict) and url in d]
    ini = (int(otros[0]["dE"]), int(otros[0]["dN"])) if otros else (0, 0)
    print(f"{sitio} · {k}: buscando punto de partida automático… / auto start…", flush=True)
    return list(_auto(D, k, r, c, h, ini)), "automático / auto"


def _bordes(a):
    from scipy.ndimage import gaussian_filter, sobel
    g = gaussian_filter(a.astype("float32"), 1.2 * max(1.0, 1.0 / PX))   # ~1,2 m en cualquier resolución (speckle a 0,35 m)
    return np.hypot(sobel(g, 0), sobel(g, 1))


def _ncc(a, b):
    a = a - a.mean(); b = b - b.mean()
    return float((a * b).sum() / max(np.sqrt((a * a).sum() * (b * b).sum()), 1e-12))


def ajustar(car, sitio):
    """Alineación DIRECTA: arrastre el radar con el mouse (o flechas) sobre el óptico; ve antes, después y SAR a la vez.
    DIRECT alignment: drag the SAR with the mouse (or arrow keys) over the optical image."""
    import matplotlib
    matplotlib.use("TkAgg")
    import matplotlib.pyplot as plt
    from matplotlib.widgets import Slider
    for km in [k for k in plt.rcParams if k.startswith("keymap.")]:
        plt.rcParams[km] = []                                    # sin atajos de matplotlib (g = cuadrícula, s = guardar…)
    S = _sitios(car)
    if sitio not in S:
        sys.exit(f"Sitio {sitio} no existe. Disponibles: {list(S)}")
    D, tr, _ = _datos(car, sitio)                               # alta resolución (0,35 m) si existe / high-res if present
    lat, lon = S[sitio]; r, c = _rc(tr, lat, lon); h = int(LADO / 2 / PX)
    q = max(1, int(round(2 / PX)))                              # bordes comparados a ~2 m / edges compared at ~2 m
    vq = max(1, int(round(1 / PX)))                             # vista previa al arrastrar a ~1 m / ~1 m preview while dragging
    f, todo, previo = _json(car)
    off, origen = {}, {}
    for k in ("umbra1", "umbra2"):
        cob = float((_ventana(D[k], r, c, h + int(MARGEN / PX)) > 0).mean())
        if cob < 0.15:                                          # esta Umbra no cubre la zona / scene does not cover the zone
            print(f"⚠️  {sitio}: {CAPAS[k][2]} no cubre la zona ({cob:.0%}) → se omite / skipped")
            continue
        off[k], origen[k] = _inicio(D, todo, previo, sitio, k, r, c, h)
    if not off:
        sys.exit(f"{sitio}: ninguna Umbra cubre la zona / no Umbra covers this zone")
    antes = _ventana(D["antes"], r, c, h); desp = _ventana(D["despues"], r, c, h); og = _ventana(D["gris"], r, c, h)
    eo = _bordes(og); umbral = np.percentile(eo, 88)
    verde = np.zeros(og.shape + (4,), "float32"); verde[eo > umbral] = (0.1, 1.0, 0.2, 0.85)
    eo_n = eo[::q, ::q]
    r0 = {k: _ncc(_bordes(_ventana(D[k], r, c, h))[::q, ::q], eo_n) for k in off}    # coincidencia sin mover / at (0, 0)
    MODOS = ["SAR + bordes del óptico (verde)", "mezcla óptico/SAR (barra)", "magenta = SAR · verde = óptico"]
    st = dict(k=list(off)[0], modo=0, alpha=0.5, drag=None, cambiado=set())

    fig = plt.figure(figsize=(16, 9.2))
    fig.canvas.manager.set_window_title(f"Ajustar {sitio}")
    gs = fig.add_gridspec(2, 4, left=0.01, right=0.99, top=0.88, bottom=0.07, wspace=0.03, hspace=0.12)
    ax_g = fig.add_subplot(gs[:, :2]); ax_a = fig.add_subplot(gs[0, 2]); ax_d = fig.add_subplot(gs[0, 3])
    ax_s = fig.add_subplot(gs[1, 2]); ax_v = fig.add_subplot(gs[1, 3])
    for ax in (ax_g, ax_a, ax_d, ax_s, ax_v):
        ax.set_xticks([]); ax.set_yticks([])
    ax_a.imshow(antes); ax_a.set_title("Antes (Vantor 21-mar)", fontsize=9)
    ax_d.imshow(desp); ax_d.set_title("Después (Vantor 29-jun)", fontsize=9)
    im_g = ax_g.imshow(og, cmap="gray", vmin=0, vmax=1); im_gv = ax_g.imshow(verde)
    im_s = ax_s.imshow(og, cmap="gray", vmin=0, vmax=1); im_v = ax_v.imshow(np.dstack([og, og, og]))
    cruces = [ax.plot([], [], "+", color="red", ms=16, mew=1.5)[0] for ax in (ax_g, ax_a, ax_d, ax_s, ax_v)]
    for ax in (ax_g, ax_a, ax_d, ax_s, ax_v):                     # cuadrícula cada 100 m / 100 m grid
        for p_ in range(0, 2 * h + 1, int(100 / PX)):
            ax.axhline(p_, color="cyan", lw=0.3, alpha=0.5); ax.axvline(p_, color="cyan", lw=0.3, alpha=0.5)
        ax.set_xlim(-0.5, 2 * h - 0.5); ax.set_ylim(2 * h - 0.5, -0.5)
    sl = Slider(fig.add_axes([0.08, 0.025, 0.35, 0.025]), "SAR ↔ óptico", 0, 1, valinit=st["alpha"])

    def sar():
        return _ventana(D[st["k"]], r, c, h, *off[st["k"]])

    def puntaje():
        return _ncc(_bordes(sar())[::q, ::q], eo_n)

    def dibujar(con_puntaje=True):
        k = st["k"]; s = sar()
        d_ = vq if st["drag"] else 1                              # al arrastrar, vista más liviana / lighter while dragging
        s, og_, desp_ = s[::d_, ::d_], og[::d_, ::d_], desp[::d_, ::d_]
        if st["modo"] == 0:
            im_g.set_data(s); im_gv.set_visible(True)
        elif st["modo"] == 1:
            im_g.set_data(np.clip((1 - st["alpha"]) * desp_ + st["alpha"] * s[..., None], 0, 1)); im_gv.set_visible(False)
        else:
            im_g.set_data(np.dstack([s, og_, s])); im_gv.set_visible(False)
        im_s.set_data(s); im_v.set_data(np.dstack([s, og_, s]))
        ax_s.set_title(f"{CAPAS[k][2]} (se mueve)", fontsize=9); ax_v.set_title("Verificación: gris = coincide", fontsize=9)
        ax_g.set_title(f"ARRASTRE aquí · modo: {MODOS[st['modo']]}", fontsize=10)
        if con_puntaje:
            st["p"] = puntaje()
        txt = " | ".join(f"{'▶ ' if kk == k else ''}{CAPAS[kk][2]}: ΔE {off[kk][0]:+d} m · ΔN {off[kk][1]:+d} m"
                         f"{' ✎' if kk in st['cambiado'] else ''}" for kk in off)
        estado = ("   ✅ GUARDADO" if st.get("guardado") and not st["cambiado"] else
                  "   ⚠️ SIN GUARDAR" if st["cambiado"] else "")
        fig.suptitle(f"{sitio}{estado} · {txt}\ncoincidencia de bordes r = {st.get('p', 0):.3f} (sin mover: {r0[k]:.3f}; más alto = mejor)\n"
                     "arrastrar = mover · flechas = 1 m · Shift+flechas = 10 m · u = cambiar Umbra · m = modo · a = afinar auto · "
                     "rueda o +/− = zoom · 0 = ver todo · g = GUARDAR · n = guardar y siguiente · q = salir", fontsize=9.5)
        fig.canvas.draw_idle()

    def mover(dE, dN):
        off[st["k"]] = [int(off[st["k"]][0] + dE), int(off[st["k"]][1] + dN)]; st["cambiado"].add(st["k"]); dibujar()

    def guardar():
        for k in off:
            todo.setdefault(sitio, {})[CAPAS[k][0]] = dict(dE=off[k][0], dN=off[k][1], variante="sin", origen="arrastre-local",
                                                         fecha=datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), lat=lat, lon=lon,
                                                         lado_m=float(LADO))
            print(f"✅ {sitio} · {k}: ΔE {off[k][0]} ΔN {off[k][1]} m")
        json.dump(todo, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"   → {f}")
        st["cambiado"].clear(); st["guardado"] = True; dibujar(False)

    EJES = (ax_g, ax_a, ax_d, ax_s, ax_v)

    def zoom(factor, cx=None, cy=None):
        """factor < 1 acerca, > 1 aleja; los 5 paneles muestran siempre la misma zona / all panels share the view."""
        x0, x1 = ax_g.get_xlim(); y1, y0 = ax_g.get_ylim()            # eje Y invertido / inverted Y
        cx = (x0 + x1) / 2 if cx is None else cx; cy = (y0 + y1) / 2 if cy is None else cy
        an = min(max((x1 - x0) * factor, 40 / PX), 2 * h)          # entre 40 m y la ventana completa
        al_ = min(max((y1 - y0) * factor, 40 / PX), 2 * h)
        nx0 = min(max(cx - (cx - x0) * an / (x1 - x0), -0.5), 2 * h - 0.5 - an)
        ny0 = min(max(cy - (cy - y0) * al_ / (y1 - y0), -0.5), 2 * h - 0.5 - al_)
        for ax in EJES:
            ax.set_xlim(nx0, nx0 + an); ax.set_ylim(ny0 + al_, ny0)
        fig.canvas.draw_idle()

    def rueda(ev):
        if ev.inaxes in EJES and ev.xdata is not None:
            zoom(0.8 if ev.button == "up" else 1.25, ev.xdata, ev.ydata)

    def tecla(ev):
        k = ev.key or ""
        if len(k) == 1 or (k.startswith("shift+") and len(k) == 7):   # «G» o «shift+g» (BLOQ MAYÚS) → «g»
            k = k[-1].lower()
        if k in ("+", "="):
            zoom(0.8); return
        if k == "-":
            zoom(1.25); return
        if k == "0":
            for ax in EJES:
                ax.set_xlim(-0.5, 2 * h - 0.5); ax.set_ylim(2 * h - 0.5, -0.5)
            fig.canvas.draw_idle(); return
        paso = 10 if k.startswith("shift+") else 1
        base = k.replace("shift+", "")
        if base in ("left", "right", "up", "down"):               # flecha = mover la IMAGEN SAR en esa dirección
            mover({"left": paso, "right": -paso}.get(base, 0), {"up": -paso, "down": paso}.get(base, 0))
        elif k == "u":
            ks = list(off); st["k"] = ks[(ks.index(st["k"]) + 1) % len(ks)]; dibujar()
        elif k == "m":
            st["modo"] = (st["modo"] + 1) % len(MODOS); dibujar(False)
        elif k == "a":
            off[st["k"]] = list(_auto(D, st["k"], r, c, h, tuple(off[st["k"]]), radio=40, ds=2)); st["cambiado"].add(st["k"]); dibujar()
        elif k == "g":
            guardar()
        elif k == "n":
            siguiente(None)
        elif k == "q":
            if st["cambiado"]:
                print("⚠️  cambios sin guardar / unsaved changes (g = guardar)")
            plt.close(fig)

    def press(ev):
        if getattr(fig.canvas.toolbar, "mode", ""):                 # lupa/mano de la barra activa: no mover el radar
            return
        if ev.inaxes in (ax_g, ax_s, ax_v) and ev.button == 1 and ev.xdata is not None:
            st["drag"] = (ev.xdata, ev.ydata, list(off[st["k"]]))

    def motion(ev):
        if ev.inaxes is not None and ev.xdata is not None:
            for cr in cruces:
                cr.set_data([ev.xdata], [ev.ydata])
        if st["drag"] and ev.xdata is not None and ev.inaxes in (ax_g, ax_s, ax_v):
            x0, y0, (e0, n0) = st["drag"]
            off[st["k"]] = [int(round(e0 - (ev.xdata - x0) * PX)), int(round(n0 + (ev.ydata - y0) * PX))]
            st["cambiado"].add(st["k"]); dibujar(False)
        else:
            fig.canvas.draw_idle()

    def release(ev):
        if st["drag"]:
            st["drag"] = None; dibujar()

    def alfa(v):
        st["alpha"] = v
        if st["modo"] == 1:
            dibujar(False)

    from matplotlib.widgets import Button

    def cambiar_umbra(_):
        ks = list(off); st["k"] = ks[(ks.index(st["k"]) + 1) % len(ks)]; dibujar()

    def cambiar_modo(_):
        st["modo"] = (st["modo"] + 1) % len(MODOS); dibujar(False)

    def siguiente(_):
        guardar(); st["siguiente"] = True; plt.close(fig)

    bts = [Button(fig.add_axes([0.47, 0.012, 0.12, 0.045]), "Guardar (g)", color="#cfe8cf", hovercolor="#9fd49f"),
           Button(fig.add_axes([0.60, 0.012, 0.12, 0.045]), "Cambiar Umbra (u)", color="#e0e0e0", hovercolor="#c8c8c8"),
           Button(fig.add_axes([0.73, 0.012, 0.12, 0.045]), "Cambiar modo (m)", color="#e0e0e0", hovercolor="#c8c8c8"),
           Button(fig.add_axes([0.86, 0.012, 0.13, 0.045]), "Guardar y siguiente (n)", color="#cfe0f5", hovercolor="#9fc2ea")]
    for b_, fn in zip(bts, (lambda _: guardar(), cambiar_umbra, cambiar_modo, siguiente)):
        b_.on_clicked(fn); b_.label.set_fontsize(8.5)
    st["botones"] = bts                                          # que no se borren de memoria / keep references
    sl.on_changed(alfa)
    for e_, fn in (("key_press_event", tecla), ("button_press_event", press), ("motion_notify_event", motion),
                   ("button_release_event", release), ("scroll_event", rueda)):
        fig.canvas.mpl_connect(e_, fn)
    print("Partida / start: " + ", ".join(f"{k} ΔE {off[k][0]} ΔN {off[k][1]} ({origen[k]})" for k in off))
    dibujar(); plt.show()
    if st["cambiado"]:
        print(f"⚠️  {sitio}: se cerró SIN GUARDAR los últimos cambios / closed without saving")
    return st.get("siguiente", False)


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
    ap.add_argument("accion", choices=["descargar", "descargar_alta", "elegir", "alinear", "ajustar", "revisar"])
    ap.add_argument("sitio", nargs="?", help="S1…S4, S5b u otro nombre (alinear); nombre de la zona nueva (elegir, por defecto S5b)")
    ap.add_argument("--umbra", choices=["umbra1", "umbra2"], help="alinear solo una Umbra")
    ap.add_argument("--carpeta", default=str(Path.home() / "guaira_local"))
    ap.add_argument("--lado", type=float, default=LADO, help=f"lado de la zona en metros (por defecto {LADO}); p. ej. 500, 1000")
    a = ap.parse_args()
    LADO = float(a.lado)                                            # tamaño de la zona para ajustar/alinear/elegir/revisar
    car = Path(a.carpeta); car.mkdir(parents=True, exist_ok=True)
    if a.accion == "descargar":
        descargar(car)
    elif a.accion == "descargar_alta":
        descargar_alta(car, [a.sitio] if a.sitio else None)
    elif a.accion == "elegir":
        elegir_sitio(car, a.sitio or "S5b")
    elif a.accion == "ajustar":
        if not a.sitio:
            _f, _todo, _ = _json(car)
            print("Zonas disponibles / available zones (✅ = ya guardada / saved):")
            for n_, (la, lo) in _sitios(car).items():
                print(f"  {'✅' if _todo.get(n_) else '  '} {n_:6s} lat {la:.6f} lon {lo:.6f}"
                      f"{'  · alta res.' if (car / 'alta' / n_ / 'umbra2.tif').exists() else ''}")
            sys.exit("Indique la zona, p. ej.: python alinear_local.py ajustar S1 --carpeta " + str(car))
        zonas = list(_sitios(car)); z = a.sitio
        while z and ajustar(car, z):                             # «Guardar y siguiente» abre la zona que sigue
            i = zonas.index(z) + 1
            z = zonas[i] if i < len(zonas) else None
            if z is None:
                print("✅ Fue la última zona / that was the last zone.")
    elif a.accion == "alinear":
        if not a.sitio:
            sys.exit("Indique el sitio, p. ej.: python alinear_local.py alinear S2")
        alinear(car, a.sitio, a.umbra)
    else:
        revisar(car)
