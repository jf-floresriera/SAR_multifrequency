# -*- coding: utf-8 -*-
"""
ESTADÍSTICAS EN LA PC TRAS ALINEAR (Umbra ↔ óptico) / Statistics on a local PC after alignment
================================================================================================
Usa, por zona, el recorte de ALTA resolución (`alinear_local.py descargar_alta`, 0,35 m/píxel, en <carpeta>/alta/<SITIO>) o, si
no existe, el de 1 m (`descargar`), y los desfases guardados con `ajustar`/`alinear` (<carpeta>/alineacion_manual_local.json).
La capa de daño se lee de Drive para escritorio (o --drive).

  python estadisticas_local.py --carpeta E:\\guaira_local
  python estadisticas_local.py --carpeta E:\\guaira_local --lado 1000 --drive "D:\\Mi unidad\\InSAR_LaGuaira_Resultados\\GUAIRA-SAR"

1) CALIDAD DEL CO-REGISTRO por sitio y Umbra (va en Métodos):
   desfase aplicado (ΔE, ΔN); correlación de bordes (NCC de magnitud de Sobel, óptico vs SAR, a ~2 m) e información mutua
   normalizada (NMI; Studholme et al., 1999) SIN mover y ALINEADO; desfase residual en 4 cuadrantes (correlación de bordes,
   paso 5 m) → RMSE de registro = incertidumbre de la alineación.
2) ÍNDICES DE BANDA X POR EDIFICIO (mismos que indices_banda_x.py / Fig. 9): σ medio, p90, CV local, fracción brillante y de
   sombra, GLCM (entropía, contraste, homogeneidad, disimilitud), tras filtro de Lee de ~2,5 m (5 px a 0,5 m en Colab;
   7 px a 0,35 m aquí), en la huella + MARGEN.
3) PRUEBAS: Kruskal–Wallis (3 clases) con tamaño de efecto ε² (Tomczak y Tomczak, 2014) y p corregido por Holm (1979) entre
   índices; δ de Cliff (Cliff, 1993) destruido vs sin daño y dañado vs sin daño con IC 95 % bootstrap; AUC = (δ + 1)/2.
4) SENSIBILIDAD A LA ALINEACIÓN: las mismas pruebas con desfase 0 (sin alinear) → cuánto cambia δ al alinear.

Salidas en <carpeta>/estadisticas/: registro_alineacion_{es,en}.csv · indices_edificios.csv · tabla_x_kruskal_cliff_{es,en}.csv ·
sensibilidad_alineacion.csv · lamina_zonas_{crudo,clasificacion}_{es,en} · fig_indices_x_local_{es,en} ·
fig9_compuesta_{es,en} = Fig. 9 del artículo (2 zonas + 4 índices) (pdf, eps, tiff, png).
Resultados PRELIMINARES locales; la Fig. 9 / Tabla 3 definitivas salen en Colab (P("indices_x")) con el mismo
alineacion_manual.json fusionado en Drive.
"""
import argparse
import ast
import gc
import sys
from pathlib import Path

import numpy as np
import pandas as pd

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import alinear_local as A  # noqa: E402

CLASES = ["destruido", "dañado", "sin_daño"]
CLASES_EN = {"destruido": "destroyed", "dañado": "damaged", "sin_daño": "undamaged"}
COL = {"destruido": "#D55E00", "dañado": "#E69F00", "sin_daño": "#0072B2"}
UMB = {"umbra1": ("Umbra 48° izq.", "Umbra 48° left"), "umbra2": ("Umbra 27° der.", "Umbra 27° right")}

# Funciones de indices_banda_x.py (lee, glcm, cliff_delta, magnitud) sin ejecutar ese script, que corre en Colab sobre Drive.
_mod = ast.parse((AQUI / "indices_banda_x.py").read_text(encoding="utf-8"))
_ns = {"np": np, "N_BOOT": 2000}
for _n in _mod.body:
    if (isinstance(_n, ast.Assign) and any(getattr(t, "id", "") == "INDICES" for t in _n.targets)) or \
            (isinstance(_n, ast.FunctionDef) and _n.name in ("lee", "glcm", "cliff_delta", "magnitud")):
        exec(compile(ast.Module([_n], []), "indices_banda_x.py", "exec"), _ns)
lee, glcm, cliff_delta, magnitud, INDICES = _ns["lee"], _ns["glcm"], _ns["cliff_delta"], _ns["magnitud"], _ns["INDICES"]


def nmi(a, b, bins=32):
    """Información mutua normalizada (H(A)+H(B))/H(A,B): 1 = independientes, 2 = idénticas."""
    m = (a > 0) & (b > 0)
    if m.sum() < 100:
        return np.nan
    j, _, _ = np.histogram2d(a[m], b[m], bins=bins)
    j = j / j.sum(); pa, pb = j.sum(1), j.sum(0)
    H = lambda p: -(p[p > 0] * np.log(p[p > 0])).sum()
    return float((H(pa) + H(pb)) / H(j.ravel()))


def desfases(car, S):
    f, todo, previo = A._json(car)
    out = {}
    LADOS.clear()
    for s in S:
        for k in ("umbra1", "umbra2"):
            url = A.CAPAS[k][0]
            v = (todo.get(s, {}) or {}).get(url) or (previo.get(s, {}) or {}).get(url)
            if v:
                out[(s, k)] = (int(v["dE"]), int(v["dN"]), v.get("origen", ""))
                if v.get("lado_m"):
                    LADOS[s] = float(v["lado_m"])                       # tamaño de la zona guardado / saved zone size
    return out


LADOS = {}
LADO_DEF, LADO_FIJO = 700.0, None


def edificios(drive):
    import geopandas as gpd
    lon0, lat0, lon1, lat1 = A.CAJA
    f = Path(drive) / "01_datos_crudos" / "danio_referencia" / "danio_referencia.gpkg"
    if not f.exists():
        sys.exit(f"No encuentro la capa de daño: {f}\nIndique --drive con la carpeta GUAIRA-SAR (Drive para escritorio).")
    ed = gpd.read_file(f, layer="edificios_danio", bbox=(lon0 - 0.02, lat0 - 0.02, lon1 + 0.02, lat1 + 0.02)).to_crs(32619)
    ed = ed[ed.clase.isin(CLASES)].explode(index_parts=False)
    ed = ed[[not (g.geom_type == "Polygon" and len(g.exterior.coords) == 7) for g in ed.geometry]]   # sin hexágonos de cuadrícula
    ed = ed[(ed.area > 20) & (ed.area < 20000)].reset_index(drop=True)
    ed["id_edificio"] = ed.index
    ed["cen_x"] = ed.geometry.centroid.x; ed["cen_y"] = ed.geometry.centroid.y
    return ed


def procesar_sitio(car, s, lat, lon, OFF, ed, margen, usados):
    """Todo lo de un sitio con SUS imágenes (alta resolución si existe): registro, índices (alineado y sin alinear) y recortes
    para la lámina. Se libera la memoria al terminar."""
    import rasterio
    from rasterio.features import rasterize
    from rasterio.transform import from_origin
    D, tr, dir_ = A._datos(car, s)
    A.LADO = LADOS.get(s, LADO_DEF) if LADO_FIJO is None else LADO_FIJO
    PX = A.PX
    r, c = A._rc(tr, lat, lon); h = int(A.LADO / 2 / PX); n = 2 * h
    q = max(1, int(round(2 / PX)))
    kl = max(3, int(round(2.5 / PX)) // 2 * 2 + 1)                 # filtro de Lee de ~2,5 m, impar / odd window
    x0, y0 = tr * (c - h, r - h)

    # 1) registro
    reg = []
    og = A._ventana(D["gris"], r, c, h); eo = A._bordes(og)[::q, ::q]
    for k in ("umbra1", "umbra2"):
        dE, dN, orig = OFF[(s, k)]
        s0 = A._ventana(D[k], r, c, h); s1 = A._ventana(D[k], r, c, h, dE, dN)
        res = []
        for fr in (-1, 1):                                           # 4 cuadrantes / four quadrants
            for fc in (-1, 1):
                e_, n_ = A._auto(D, k, r + fr * h // 2, c + fc * h // 2, h // 2, (dE, dN), radio=30, ds=q)
                res.append((e_ - dE, n_ - dN))
        res = np.array(res, float)
        reg.append(dict(sitio=s, umbra=k, resolucion_m=PX, dE_m=dE, dN_m=dN, desplazamiento_m=round(float(np.hypot(dE, dN)), 1),
                        origen=orig, ncc_bordes_sin_mover=round(A._ncc(A._bordes(s0)[::q, ::q], eo), 3),
                        ncc_bordes_alineado=round(A._ncc(A._bordes(s1)[::q, ::q], eo), 3),
                        nmi_sin_mover=round(nmi(s0[::q, ::q], og[::q, ::q]), 4), nmi_alineado=round(nmi(s1[::q, ::q], og[::q, ::q]), 4),
                        residuo_dE_cuadrantes=" ".join(f"{x:+.0f}" for x in res[:, 0]),
                        residuo_dN_cuadrantes=" ".join(f"{x:+.0f}" for x in res[:, 1]),
                        rmse_registro_m=round(float(np.sqrt((res ** 2).sum(1).mean())), 1)))

    # 3) recortes para la lámina (≤ ~900 px) / downsampled crops for the sheet
    d = max(1, n // 900)
    lam = dict(sitio=s, lat=lat, lon=lon, lado_m=n * PX, x0=x0, y0=y0, px=PX,
               img=[A._ventana(D["antes"], r, c, h)[::d, ::d], A._ventana(D["despues"], r, c, h)[::d, ::d]] +
                   [A._ventana(D[k], r, c, h, *OFF[(s, k)][:2])[::d, ::d] for k in ("umbra1", "umbra2")],
               off={k: OFF[(s, k)][:2] for k in ("umbra1", "umbra2")})
    del D; gc.collect()

    # 2) índices por edificio, con la amplitud original (sin estirar) / per-building indices on raw amplitude
    lado = n * PX
    dentro = (ed.cen_x >= x0) & (ed.cen_x < x0 + lado) & (ed.cen_y <= y0) & (ed.cen_y > y0 - lado) & ~ed.id_edificio.isin(usados)
    en_v = ed[dentro]
    usados |= set(en_v.id_edificio)
    lam["edificios"] = en_v[["clase", "geometry"]].copy()
    filas = []
    for k in ("umbra1", "umbra2"):
        with rasterio.open(dir_ / f"{k}.tif") as s_:
            raw = s_.read(1).astype("float64")
        for sin_al in (False, True):
            dE, dN = (0, 0) if sin_al else OFF[(s, k)][:2]
            amp = A._ventana(raw, r, c, h, dE, dN)
            I = lee(np.where(amp > 0, amp ** 2, np.nan), k=kl)
            db = 10 * np.log10(np.where(I > 0, I, np.nan))
            p95, p10 = np.nanpercentile(db, 95), np.nanpercentile(db, 10)
            for _, e in en_v.iterrows():
                g = e.geometry.buffer(margen)
                bx0, by0, bx1, by1 = g.bounds
                c0 = max(int(np.floor((bx0 - x0) / PX)), 0); c1 = min(int(np.ceil((bx1 - x0) / PX)), n)
                r0 = max(int(np.floor((y0 - by1) / PX)), 0); r1 = min(int(np.ceil((y0 - by0) / PX)), n)
                if c1 - c0 < 3 or r1 - r0 < 3:
                    continue
                m = rasterize([(g, 1)], out_shape=(r1 - r0, c1 - c0), transform=from_origin(x0 + c0 * PX, y0 - r0 * PX, PX, PX),
                              fill=0, dtype="uint8").astype(bool)
                dbw, Iw = db[r0:r1, c0:c1], I[r0:r1, c0:c1]
                m &= np.isfinite(dbw)
                if m.sum() < 30:
                    continue
                v, vl = dbw[m], Iw[m]
                fila = dict(sitio=s, umbra=k, alineacion="sin_alinear" if sin_al else "alineado", resolucion_m=PX,
                            id_edificio=int(e.id_edificio), clase=e.clase, fuente=e.get("fuente", ""),
                            area_m2=round(float(e.geometry.area), 1), n_pix=int(m.sum()),
                            media_db=float(np.nanmean(v)), mediana_db=float(np.nanmedian(v)), p90_db=float(np.nanpercentile(v, 90)),
                            cv=float(np.nanstd(vl) / max(np.nanmean(vl), 1e-12)), frac_brillante=float((v > p95).mean()),
                            frac_sombra=float((v < p10).mean()))
                fila.update(glcm(dbw, m))
                filas.append(fila)
        del raw; gc.collect()
    print(f"   {s}: {len(en_v)} edificios / buildings · {PX} m/píxel · Lee {kl}×{kl}", flush=True)
    return reg, filas, lam


def pruebas(T):
    from scipy.stats import kruskal
    tab = []
    for (k, al), Tu in T.groupby(["umbra", "alineacion"]):
        bloque = []
        for ind, (nes, nen) in INDICES.items():
            g = [Tu.loc[Tu.clase == c, ind].dropna().values for c in CLASES]
            if min(len(x) for x in g) < 5:
                continue
            H, p = kruskal(*g); N = sum(len(x) for x in g)
            d1, l1, h1 = cliff_delta(g[0], g[2]); d2, l2, h2 = cliff_delta(g[1], g[2])
            bloque.append(dict(umbra=k, alineacion=al, clave=ind, indice=nes, index=nen,
                               n_destruido=len(g[0]), n_danado=len(g[1]), n_sin_dano=len(g[2]),
                               mediana_destruido=np.median(g[0]), mediana_danado=np.median(g[1]), mediana_sin_dano=np.median(g[2]),
                               H=H, p=p, epsilon2=(H - 3 + 1) / (N - 3),
                               delta_destruido_vs_sin=d1, ic95_dest=f"[{l1:.2f}, {h1:.2f}]", auc_destruido=(d1 + 1) / 2,
                               magnitud_dest=magnitud(d1)[0],
                               delta_danado_vs_sin=d2, ic95_dan=f"[{l2:.2f}, {h2:.2f}]", auc_danado=(d2 + 1) / 2,
                               magnitud_dan=magnitud(d2)[0]))
        if bloque:                                                   # Holm entre índices / Holm across indices
            ps = np.array([b["p"] for b in bloque]); o = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
            for i, j in enumerate(o):
                run = max(run, min(1, (m - i) * ps[j])); adj[j] = run
            for b, a in zip(bloque, adj):
                b["p_holm"] = a
            tab += bloque
    R = pd.DataFrame(tab)
    R["orden"] = R.delta_destruido_vs_sin.abs()
    return R.sort_values(["umbra", "alineacion", "orden"], ascending=[True, True, False]).drop(columns="orden")


def _ejes_geograficos(ax, x0, y0, lado, idi, ultima=True):
    """Marcas de latitud (izquierda) y longitud (abajo) en grados decimales, como en los mapas del artículo; el panel está en
    metros UTM 19N locales (0..lado) y la convergencia de meridianos en 1 km es despreciable."""
    from pyproj import Transformer
    inv = Transformer.from_crs(32619, 4326, always_xy=True); dir_ = Transformer.from_crs(4326, 32619, always_xy=True)
    lon0, lat1 = inv.transform(x0, y0); lon1, lat0 = inv.transform(x0 + lado, y0 - lado)
    paso = 0.002 if lado <= 800 else 0.004
    lons = np.arange(np.ceil(lon0 / paso) * paso, lon1, paso); lats = np.arange(np.ceil(lat0 / paso) * paso, lat1, paso)
    lc, la = (lon0 + lon1) / 2, (lat0 + lat1) / 2
    ax.set_xticks([dir_.transform(v, la)[0] - x0 for v in lons]); ax.set_xticklabels([f"{v:.3f}" for v in lons])
    ax.set_yticks([y0 - dir_.transform(lc, v)[1] for v in lats]); ax.set_yticklabels([f"{v:.3f}" for v in lats])
    ax.tick_params(labelsize=5.5, length=2, pad=1)
    plt_ = ax.figure
    if ultima:
        ax.set_xlabel("Longitud (°)" if idi == "es" else "Longitude (°)", fontsize=6, labelpad=1)


COLS_LAM = {"es": ["Antes (Vantor 21-mar-2026)", "Después (Vantor 29-jun-2026)", "Umbra 48° izq. (30-jun)", "Umbra 27° der. (2-jul)"],
            "en": ["Before (Vantor 21 Mar 2026)", "After (Vantor 29 Jun 2026)", "Umbra 48° left (30 Jun)", "Umbra 27° right (2 Jul)"]}


def _fila_lamina(fila_ax, L, idi, contornos, titulos, ultima, clases=("sin_daño", "dañado", "destruido")):
    """Una zona (fila): antes | después | Umbra 48° | Umbra 27°, con escala, norte y marcas geográficas."""
    import matplotlib.patheffects as pe
    halo = [pe.withStroke(linewidth=2.2, foreground="black")]
    lado = L["lado_m"]; x0, y0 = L["x0"], L["y0"]
    for j, (ax, im) in enumerate(zip(fila_ax, L["img"])):
        ax.imshow(im, cmap="gray" if im.ndim == 2 else None, extent=(0, lado, lado, 0), interpolation="antialiased")
        if contornos:
            for cl in clases:
                for g in L["edificios"][L["edificios"].clase == cl].geometry:
                    for p_ in getattr(g, "geoms", [g]):
                        xx, yy = p_.exterior.xy
                        ax.plot(np.array(xx) - x0, y0 - np.array(yy), color=COL[cl], lw=0.3 if cl == "sin_daño" else 0.55)
        ax.set_xlim(0, lado); ax.set_ylim(lado, 0); ax.set_xticks([]); ax.set_yticks([])
        if titulos:
            ax.set_title(COLS_LAM[idi][j], fontsize=6.5, pad=3)
    _ejes_geograficos(fila_ax[0], x0, y0, lado, idi, ultima=ultima)
    fila_ax[0].set_ylabel(f"{L['sitio']} · {lado:.0f} × {lado:.0f} m\n" + ("Latitud (°)" if idi == "es" else "Latitude (°)"),
                          fontsize=6.5, labelpad=2)
    esc = 100 if lado <= 800 else 200                                    # barra de escala / scale bar
    fila_ax[0].plot([0.04 * lado, 0.04 * lado + esc], [0.94 * lado] * 2, color="white", lw=2.2, solid_capstyle="butt",
                    path_effects=[pe.withStroke(linewidth=3.4, foreground="black")])
    fila_ax[0].text(0.04 * lado, 0.905 * lado, f"{esc} m", color="white", fontsize=6.3, va="bottom", path_effects=halo)
    fila_ax[1].text(0.97 * lado, 0.05 * lado, "N ↑", color="white", fontsize=6.3, va="top", ha="right", path_effects=halo)


def lamina(LAM, salida, contornos=True):
    """Lámina por zona (filas) × antes | después | Umbra 48° | Umbra 27° (alineadas). Cada zona con SU tamaño (lado_m).
    contornos=False → imágenes en crudo (visualización); True → con la clasificación de daño de cada edificio."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    from estilo_figuras import guardar_formatos
    base = "lamina_zonas_clasificacion" if contornos else "lamina_zonas_crudo"
    rutas = []
    for idi in ("es", "en"):
        H = 1.80 * len(LAM) + 0.25 + (0.55 if contornos else 0.3)       # filas juntas: solo el espacio de las marcas de longitud
        fig, axs = plt.subplots(len(LAM), 4, figsize=(7.2, H), squeeze=False)
        for i, L in enumerate(LAM):
            _fila_lamina(axs[i], L, idi, contornos, titulos=(i == 0), ultima=(i == len(LAM) - 1))
        if contornos:
            fig.legend(handles=[Patch(fc="none", ec=COL[c], lw=1.2, label=c.replace("_", " ") if idi == "es" else CLASES_EN[c])
                                for c in CLASES], loc="lower center", ncol=3, fontsize=7, frameon=False,
                       title="Clase de daño (HOTOSM / Copernicus EMS)" if idi == "es" else "Damage class (HOTOSM / Copernicus EMS)",
                       title_fontsize=7)
        fig.subplots_adjust(left=0.105, right=0.995, top=1 - 0.22 / H, bottom=((0.62 if contornos else 0.32) / H),
                            hspace=0.13, wspace=0.03)
        rutas += guardar_formatos(fig, str(salida / f"{base}_{idi}"))
        plt.close(fig)
    return rutas


def _caja(ax, T, R, k, clave, idi, rotulo_y=None):
    """Cajas por clase de daño de un índice X (alineado), con δ (y δ sin alinear), ε² y p de Holm en el título."""
    Tu = T[(T.umbra == k) & (T.alineacion == "alineado")]
    rr = R[(R.umbra == k) & (R.alineacion == "alineado") & (R.clave == clave)].iloc[0]
    datos = [Tu.loc[Tu.clase == c, clave].dropna() for c in CLASES]
    bp = ax.boxplot(datos, widths=0.6, showfliers=False, patch_artist=True, medianprops=dict(color="k", lw=1))
    for b_, c in zip(bp["boxes"], CLASES):
        b_.set_facecolor(COL[c]); b_.set_alpha(0.75)
    ax.set_xticks([1, 2, 3])
    ax.set_xticklabels([f"{c.replace('_', ' ') if idi == 'es' else CLASES_EN[c]}\nn={len(d)}" for c, d in zip(CLASES, datos)], fontsize=5.5 if idi == "es" else 5.0)
    s0 = R[(R.umbra == k) & (R.alineacion == "sin_alinear") & (R.clave == clave)]
    d0 = f" ({'sin alinear' if idi == 'es' else 'unaligned'} {s0.delta_destruido_vs_sin.iloc[0]:+.2f})" if len(s0) else ""
    ax.set_title((f"{UMB[k][0 if idi == 'es' else 1]} · " if rotulo_y is None else "") +
                 f"{rr['indice'] if idi == 'es' else rr['index']}\nδ = {rr.delta_destruido_vs_sin:+.2f}{d0}\n"
                 f"ε² = {rr.epsilon2:.3f} · p_Holm " + (f"= {rr.p_holm:.1e}" if rr.p_holm >= 1e-4 else "< 1e-04"), fontsize=5.8)
    ax.tick_params(labelsize=5.5)
    if rotulo_y:
        ax.set_ylabel(rotulo_y, fontsize=7)


def figura_indices(T, R, salida, res_txt):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from estilo_figuras import guardar_formatos
    rutas = []
    Ra = R[R.alineacion == "alineado"]
    umbras = [k for k in ("umbra1", "umbra2") if k in set(Ra.umbra)]
    for idi in ("es", "en"):
        fig, axs = plt.subplots(len(umbras), 4, figsize=(7.2, 2.3 * len(umbras) + 0.4), squeeze=False)
        for i, k in enumerate(umbras):
            for j, (ax, (_, rr)) in enumerate(zip(axs[i], Ra[Ra.umbra == k].head(4).iterrows())):
                _caja(ax, T, R, k, rr.clave, idi, rotulo_y=UMB[k][0 if idi == "es" else 1] if j == 0 else "")
        # sin título interno (norma SRL); la resolución y el método van en el pie de figura / no internal title (SRL)
        fig.tight_layout()
        rutas += guardar_formatos(fig, str(salida / f"fig_indices_x_local_{idi}"))
        plt.close(fig)
    return rutas


ZONAS_FIG9 = ("S2", "S1")              # más edificios destruidos en la escena de 27° (29 y 15) / most destroyed buildings


def figura_compuesta(LAM, T, R, salida, zonas=ZONAS_FIG9):
    """Fig. 9 del artículo: (a) dos zonas con antes/después Vantor y Umbra 48°/27° co-registradas, con el contorno de los
    edificios DESTRUIDOS; (b) cajas de los dos índices que más separan en cada escena (CV local y fracción de sombra).
    Las 5 zonas completas y los 8 índices quedan en el suplemento (láminas y fig_indices_x_local)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from estilo_figuras import guardar_formatos
    LZ = [L for z in zonas for L in LAM if L["sitio"] == z]
    Ra = R[R.alineacion == "alineado"]
    cajas = []
    for k in ("umbra2", "umbra1"):                                       # 27° primero: la que más separa / strongest first
        if k in set(Ra.umbra):
            cajas += [(k, c) for c in Ra[Ra.umbra == k].head(2).clave]
    rutas = []
    for idi in ("es", "en"):
        alto_a = 1.80 * len(LZ) + 0.35
        H = alto_a + 2.5
        fig = plt.figure(figsize=(7.2, H))
        corte = 1 - alto_a / H                                            # frontera (a)|(b) en fracción de la figura
        gs1 = fig.add_gridspec(len(LZ), 4, left=0.105, right=0.995, top=1 - 0.22 / H, bottom=corte + 0.18 / H,
                               hspace=0.13, wspace=0.03)
        for i, L in enumerate(LZ):
            _fila_lamina([fig.add_subplot(gs1[i, j]) for j in range(4)], L, idi, True, titulos=(i == 0),
                         ultima=(i == len(LZ) - 1), clases=("destruido",))
        gs2 = fig.add_gridspec(1, len(cajas), left=0.075, right=0.995, top=corte - 0.62 / H, bottom=0.36 / H, wspace=0.42)
        for j, (k, clave) in enumerate(cajas):
            _caja(fig.add_subplot(gs2[0, j]), T, R, k, clave, idi)
        fig.text(0.005, 1 - 0.04 / H, "(a)", fontsize=9, fontweight="bold", va="top")
        fig.text(0.005, corte - 0.12 / H, "(b)", fontsize=9, fontweight="bold", va="top")
        fig.legend(handles=[Line2D([], [], color=COL["destruido"], lw=1.2,
                                   label="contorno: edificio destruido (HOTOSM / Copernicus EMS)" if idi == "es"
                                   else "outline: destroyed building (HOTOSM / Copernicus EMS)")],
                   loc="upper right", bbox_to_anchor=(0.995, corte - 0.02 / H), fontsize=6.5, frameon=False)
        rutas += guardar_formatos(fig, str(salida / f"fig9_compuesta_{idi}"))
        plt.close(fig)
    return rutas


def _cargar_T_R(sal):
    """Para --solo-laminas: índices por edificio ya calculados; las pruebas se recalculan (la tabla guardada está redondeada,
    y δ, ε² y p no dependen del bootstrap) / per-building indices reloaded, tests recomputed exactly."""
    T = pd.read_csv(sal / "indices_edificios.csv")
    return T, pruebas(T)


EN_REG = {"sitio": "site", "resolucion_m": "resolution_m", "desplazamiento_m": "shift_m", "origen": "source",
          "ncc_bordes_sin_mover": "edge_ncc_unshifted", "ncc_bordes_alineado": "edge_ncc_aligned", "nmi_sin_mover": "nmi_unshifted",
          "nmi_alineado": "nmi_aligned", "residuo_dE_cuadrantes": "residual_dE_quadrants", "residuo_dN_cuadrantes": "residual_dN_quadrants",
          "rmse_registro_m": "registration_rmse_m"}
EN_TAB = {"alineacion": "alignment", "n_destruido": "n_destroyed", "n_danado": "n_damaged", "n_sin_dano": "n_undamaged",
          "mediana_destruido": "median_destroyed", "mediana_danado": "median_damaged", "mediana_sin_dano": "median_undamaged",
          "delta_destruido_vs_sin": "delta_destroyed_vs_undamaged", "ic95_dest": "ci95_destroyed", "auc_destruido": "auc_destroyed",
          "magnitud_dest": "magnitude_destroyed", "delta_danado_vs_sin": "delta_damaged_vs_undamaged", "ic95_dan": "ci95_damaged",
          "auc_danado": "auc_damaged", "magnitud_dan": "magnitude_damaged"}


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--carpeta", default=str(Path.home() / "guaira_local"))
    ap.add_argument("--drive", default=r"D:\Mi unidad\InSAR_LaGuaira_Resultados\GUAIRA-SAR")
    ap.add_argument("--margen", type=float, default=10.0, help="margen alrededor de la huella (m), como en Colab")
    ap.add_argument("--boot", type=int, default=2000)
    ap.add_argument("--lado", type=float, default=None, help="lado de TODAS las zonas en m (por defecto: el guardado con cada zona, o 700)")
    ap.add_argument("--solo-laminas", action="store_true", help="solo las láminas (crudo y clasificación), sin estadísticas")
    a = ap.parse_args()
    LADO_FIJO = a.lado; _ns["N_BOOT"] = a.boot
    car = Path(a.carpeta); sal = car / "estadisticas"; sal.mkdir(exist_ok=True)
    S = A._sitios(car); OFF = desfases(car, S)
    completos = [s for s in S if all((s, k) in OFF for k in ("umbra1", "umbra2"))]
    faltan = [s for s in S if s not in completos]
    print(f"Sitios alineados (las 2 Umbra) / aligned sites: {completos or 'ninguno / none'}")
    if faltan:
        print(f"⚠️  Sin alinear (se omiten) / not aligned (skipped): {faltan} → python alinear_local.py ajustar <SITIO> --carpeta {car}")
    if not completos:
        sys.exit("Primero alinee al menos un sitio y pulse g (guardar). / Align at least one site first.")

    ed = edificios(a.drive)
    if a.solo_laminas:                                               # rápido: solo recortes y láminas / sheets only
        LAM = []
        for s_ in completos:
            D, tr, _ = A._datos(car, s_)
            A.LADO = LADOS.get(s_, LADO_DEF) if LADO_FIJO is None else LADO_FIJO
            r, c = A._rc(tr, *S[s_]); h = int(A.LADO / 2 / A.PX); n = 2 * h; x0, y0 = tr * (c - h, r - h); d = max(1, n // 900)
            lado = n * A.PX
            dentro = (ed.cen_x >= x0) & (ed.cen_x < x0 + lado) & (ed.cen_y <= y0) & (ed.cen_y > y0 - lado)
            LAM.append(dict(sitio=s_, lat=S[s_][0], lon=S[s_][1], lado_m=lado, x0=x0, y0=y0,
                            img=[A._ventana(D["antes"], r, c, h)[::d, ::d], A._ventana(D["despues"], r, c, h)[::d, ::d]] +
                                [A._ventana(D[k], r, c, h, *OFF[(s_, k)][:2])[::d, ::d] for k in ("umbra1", "umbra2")],
                            off={k: OFF[(s_, k)][:2] for k in ("umbra1", "umbra2")}, edificios=ed[dentro][["clase", "geometry"]]))
            del D; gc.collect()
        rutas_ = lamina(LAM, sal, False) + lamina(LAM, sal, True)
        if (sal / "indices_edificios.csv").exists():
            rutas_ += figura_compuesta(LAM, *_cargar_T_R(sal), sal)
        for ruta, mb in rutas_:
            if ruta.endswith(".png"):
                print(f"   {ruta} ({mb} MB)")
        sys.exit(0)
    print("\nPor sitio / per site (registro, índices alineado y sin alinear, recortes) …", flush=True)
    REG, FIL, LAM, usados = [], [], [], set()
    for s in completos:
        reg, fil, lam = procesar_sitio(car, s, *S[s], OFF, ed, a.margen, usados)
        REG += reg; FIL += fil; LAM.append(lam)

    G = pd.DataFrame(REG)
    G.to_csv(sal / "registro_alineacion_es.csv", index=False)
    G.rename(columns=EN_REG).to_csv(sal / "registro_alineacion_en.csv", index=False)
    print("\n1) Calidad del co-registro / registration quality\n" + G.to_string(index=False))

    T = pd.DataFrame(FIL)
    T.to_csv(sal / "indices_edificios.csv", index=False)
    print("\n2) Edificios por clase / buildings per class\n" +
          T[T.alineacion == "alineado"].groupby(["umbra", "clase"]).size().unstack(fill_value=0).to_string())

    print("\n3) Kruskal–Wallis, ε², Holm, δ de Cliff (IC 95 %), AUC …", flush=True)
    R = pruebas(T)
    R.drop(columns=["index", "clave"]).round(4).to_csv(sal / "tabla_x_kruskal_cliff_es.csv", index=False)
    en = R.drop(columns=["indice", "clave"]).rename(columns=EN_TAB)
    en["alignment"] = en["alignment"].map({"alineado": "aligned", "sin_alinear": "unaligned"})
    en["magnitude_destroyed"] = [magnitud(x)[1] for x in R.delta_destruido_vs_sin]
    en["magnitude_damaged"] = [magnitud(x)[1] for x in R.delta_danado_vs_sin]
    en.round(4).to_csv(sal / "tabla_x_kruskal_cliff_en.csv", index=False)
    cols = ["umbra", "indice", "n_destruido", "n_danado", "n_sin_dano", "epsilon2", "p_holm", "delta_destruido_vs_sin", "ic95_dest",
            "auc_destruido", "delta_danado_vs_sin"]
    print(R[R.alineacion == "alineado"][cols].round(3).to_string(index=False))

    print("\n4) Sensibilidad a la alineación / alignment sensitivity (δ destruido vs sin daño):")
    P = R.pivot_table(index=["umbra", "indice"], columns="alineacion", values="delta_destruido_vs_sin")
    if {"alineado", "sin_alinear"} <= set(P.columns):
        P["cambio"] = P.alineado.abs() - P.sin_alinear.abs()
        print(P.round(3).sort_values("cambio", ascending=False).to_string())
        P.round(4).to_csv(sal / "sensibilidad_alineacion.csv")

    res = sorted(set(G.resolucion_m))
    res_txt = " / ".join(f"{x:g} m/píxel" for x in res)
    print("\n5) Figuras …", flush=True)
    for ruta, mb in lamina(LAM, sal, False) + lamina(LAM, sal, True) + figura_indices(T, R, sal, res_txt) + \
            figura_compuesta(LAM, T, R, sal):
        if ruta.endswith(".png"):
            print(f"   {ruta} ({mb} MB)")
    print(f"\n✅ Listo / done → {sal}")
