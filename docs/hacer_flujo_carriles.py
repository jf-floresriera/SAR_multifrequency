# -*- coding: utf-8 -*-
"""
Diagrama de flujo metodológico por carriles (una fila por pregunta), dibujado con código (sin IA generativa).
Methodology workflow as swimlanes (one row per research question), drawn with code (no generative AI).

  python docs/hacer_flujo_carriles.py [carpeta]  -> <carpeta o docs/img>/flujo_metodologia_{es,en}.{png,pdf,eps,tiff}
Es la Fig. 3 del manuscrito (reemplaza al bosquejo docs/hacer_bosquejo_flujo.py). / Figure 3 of the manuscript.
Las cifras salen del manuscrito (Tablas 2-3, Tabla S3). / Numbers come from the manuscript.
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.patches import Arc, Circle, Ellipse, FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle

import logging
logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)
plt.rcParams.update({"font.family": ["Arial", "Liberation Sans", "DejaVu Sans"], "pdf.fonttype": 42,
                     "svg.fonttype": "none"})

COL = dict(C="#D55E00", L="#009E73", X="#0072B2", O="#7B3294", R="#6B6B6B", T="#1D7874")
INK = "#2B2B2B"
LANE = ["#E8F1EE", "#F6EEE6", "#EAF0F7", "#F0EAF3", "#EFEFEF"]


def tint(c, a=0.9):
    r = np.array(to_rgb(c)); return tuple(r + (1 - r) * a)


def dark(c, a=0.2):
    return tuple(np.array(to_rgb(c)) * (1 - a))


# ------------------------------------------------------------------ icons
def ic_satellite(ax, cx, cy, s, c):
    b = s * 0.24
    ax.add_patch(FancyBboxPatch((cx - b / 2, cy - b / 2 + s * .08), b, b, boxstyle=f"round,pad=0,rounding_size={b*.15}",
                                fc=c, ec=dark(c, .35), lw=.5, zorder=6))
    pw, ph = s * 0.28, s * 0.16
    for sg in (-1, 1):
        x0 = cx + sg * (b / 2 + s * .04) - (pw if sg < 0 else 0)
        ax.add_patch(Rectangle((x0, cy + s * .08 - ph / 2), pw, ph, fc=tint(c, .55), ec=dark(c, .35), lw=.5, zorder=6))
    for r in (0.15, 0.24):
        ax.add_patch(Arc((cx, cy - b / 2 + s * .08), r * s * 2, r * s * 2, theta1=235, theta2=305, color=c, lw=.8, zorder=6))


def ic_camera(ax, cx, cy, s, c):
    w, h = s * .62, s * .42
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h, boxstyle=f"round,pad=0,rounding_size={s*.06}", fc=c,
                                ec=dark(c, .35), lw=.5, zorder=6))
    ax.add_patch(Circle((cx, cy), h * .33, fc="white", ec=dark(c, .35), lw=.5, zorder=7))


def ic_buildings(ax, cx, cy, s, c):
    base = cy - s * .26
    for dx, w, h in ((-0.27, .17, .40), (-0.07, .2, .52)):
        ax.add_patch(Rectangle((cx + dx * s, base), w * s, h * s, fc=tint(c, .25), ec=dark(c, .3), lw=.5, zorder=6))
    for px, py in ((0, 0), (.08, 0), (.04, .07)):
        x = cx + .18 * s + px * s; y = base + py * s
        ax.add_patch(Polygon([(x, y), (x + .09 * s, y), (x + .045 * s, y + .08 * s)], fc=COL["C"], ec="none", zorder=6))


def ic_fringes(ax, cx, cy, s):
    cm = plt.get_cmap("twilight_shifted"); R = s * .34
    for k in range(8, 0, -1):
        ax.add_patch(Ellipse((cx, cy), 2 * R * k / 8, 1.6 * R * k / 8, fc=cm((k % 4) / 4 + .1), ec="none", zorder=6))


def ic_speckle(ax, cx, cy, s, c):
    rng = np.random.default_rng(3); n = 5; px = s * .30 / n
    for side, noisy in ((-1, False), (1, True)):
        x0 = cx + side * s * .21 - s * .15; y0 = cy - s * .15
        v = rng.random((n, n)) if noisy else np.clip(.55 + .1 * rng.standard_normal((n, n)), 0, 1)
        for i in range(n):
            for j in range(n):
                g = .25 + .6 * v[i, j]; rc = np.array(to_rgb(c))
                ax.add_patch(Rectangle((x0 + i * px, y0 + j * px), px, px, fc=tuple(g * rc + (1 - g)), ec="none", zorder=6))


def ic_coreg(ax, cx, cy, s, c):
    a = s * .34
    ax.add_patch(Rectangle((cx - a * .85, cy - a * .25), a, a * .75, fc=tint(COL["O"], .55), ec=COL["O"], lw=.5, zorder=6))
    ax.add_patch(Rectangle((cx - a * .15, cy - a * .5), a, a * .75, fc=tint(c, .45), ec=c, lw=.5, zorder=7))


def _axes(ax, cx, cy, s):
    x0, y0, w, h = cx - s * .28, cy - s * .22, s * .56, s * .44
    ax.plot([x0, x0, x0 + w], [y0 + h, y0, y0], color=INK, lw=.5, zorder=6); return x0, y0, w, h


def ic_lines(ax, cx, cy, s):
    x0, y0, w, h = _axes(ax, cx, cy, s); x = np.linspace(0, 1, 20)
    ax.plot(x0 + x * w, y0 + (.15 + .7 * x ** 1.4) * h, color=COL["C"], lw=.9, zorder=7)
    ax.plot(x0 + x * w, y0 + (.1 + .72 * x ** 1.3) * h, color=COL["L"], lw=.9, ls=(0, (2, 1)), zorder=7)


def ic_box(ax, cx, cy, s):
    x0, y0, w, h = _axes(ax, cx, cy, s)
    for k, (m, c) in enumerate(((.35, COL["C"]), (.62, COL["L"]))):
        xb = x0 + w * (.18 + .42 * k); bw = w * .26
        ax.add_patch(Rectangle((xb, y0 + h * (m - .15)), bw, h * .3, fc=tint(c, .35), ec=c, lw=.5, zorder=7))


def ic_roc(ax, cx, cy, s, c=COL["X"]):
    x0, y0, w, h = _axes(ax, cx, cy, s); x = np.linspace(0, 1, 30)
    ax.plot([x0, x0 + w], [y0, y0 + h], color="#999999", lw=.5, ls=(0, (1.5, 1)), zorder=6)
    ax.plot(x0 + x * w, y0 + x ** .45 * h, color=c, lw=.9, zorder=7)


def ic_grid(ax, cx, cy, s):
    a = s * .17; x0 = cx - 1.5 * a; y0 = cy - 1.5 * a
    cs = ["#d9d9d9", "#bdbdbd", "#a0a0a0", "#e8e8e8", "#c9c9c9"]; f = [[0, 1, 2], [3, 4, 0], [1, 2, 3]]
    for i in range(3):
        for j in range(3):
            ax.add_patch(Rectangle((x0 + i * a, y0 + j * a), a, a, fc=cs[f[i][j]], ec="white", lw=.6, zorder=6))


def ic_notebook(ax, cx, cy, s, c):
    w, h = s * .42, s * .52
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h, boxstyle=f"round,pad=0,rounding_size={s*.04}", fc="white",
                                ec=c, lw=.6, zorder=6))
    for k in range(3):
        ax.plot([cx - w * .3, cx + w * .3], [cy + h * (.22 - k * .2)] * 2, color=c, lw=.5, zorder=7)


def ic_cloud(ax, cx, cy, s, c):
    for dx, dy, r in ((-.13, -.03, .13), (0, .05, .17), (.14, -.03, .12)):
        ax.add_patch(Circle((cx + dx * s, cy + dy * s), r * s, fc=c, ec="none", zorder=6))


def ic_code(ax, cx, cy, s, c):
    ax.text(cx, cy, "</>", ha="center", va="center", fontsize=7, fontweight="bold", color=c, zorder=7)


def ic_doi(ax, cx, cy, s, c):  # caja de archivo / archive box
    ax.add_patch(Rectangle((cx - s * .24, cy - s * .2), s * .48, s * .28, fc=c, ec="none", zorder=6))
    ax.add_patch(Rectangle((cx - s * .28, cy + s * .08), s * .56, s * .1, fc=dark(c, .2), ec="none", zorder=6))
    ax.add_patch(Rectangle((cx - s * .07, cy - s * .04), s * .14, s * .05, fc="white", ec="none", zorder=7))


ICONS = dict(fr=ic_fringes, ln=ic_lines, bx=ic_box, roc=ic_roc, grd=ic_grid)

# ------------------------------------------------------------------ text
# chips: (band key, label, icon)  ·  boxes: (icon, title, [lines])  ·  result: (big text, small text)
T = {
 "es": dict(
  head=["Pregunta", "Datos", "Procesamiento", "Análisis", "Resultado"],
  lanes=[
   ("1", "¿C y L miden\nlo mismo?", [("C", "Sentinel-1 (C)", "sat"), ("L", "NISAR (L)", "sat")],
    ("fr", "Armonización InSAR", ["LOS (mm), grilla 0,0008°", "Coh ≥ 0,3; ionosfera (L)", "Troposfera: GACOS"]),
    ("ln", "C frente a L", ["Perfil a 66,95° O", "R², RMSE"]),
    ("≈ 400 mm al oeste", "Dextral; R² Este 0,62"), "L"),
   ("2", "¿Dónde hay\nseñal útil?", [("C", "Sentinel-1 (C)", "sat"), ("L", "NISAR (L)", "sat")],
    ("sp", "Coherencia", ["Cosísmica, por píxel", "Clases ESA WorldCover"]),
    ("bx", "Por cobertura", ["Kruskal–Wallis", "δ de Cliff"]),
    ("L 60 % · C 28 %", "en bosque (coh ≥ 0,3)"), "C"),
   ("3", "¿Qué detecta\nel colapso?", [("C", "C y L, pre y co", "sat"), ("R", "Daño de referencia", "bld")],
    ("sp", "Pérdida de coherencia", ["ΔCOH = pre − co", "por edificio (55 069)"]),
    ("roc", "Colapso vs. intacto", ["δ de Cliff; AUC"]),
    ("AUC  C 0,57–0,60", "L 0,63–0,66"), "C"),
   ("", "", [("X", "Umbra (X)", "sat"), ("O", "Vantor (óptico)", "cam")],
    ("cr", "Co-registro banda X", ["Desfase corregido:", "100–250 m", "CV local, sombra, GLCM"]),
    ("roc", "Colapso vs. intacto", ["KW, ε², Holm; AUC"]),
    ("AUC  X 0,67–0,70", "solo con co-registro"), "X"),
   ("4", "¿La deformación\npredice el daño?", [("L", "LOS de la fila 1", "fr"), ("R", "Daño de referencia", "bld")],
    ("grd", "Gradiente y distancia", ["|∇LOS|; distancia a la falla"]),
    ("roc", "Regresión logística", ["VC espacial", "bloques de 2 km"]),
    ("AUC 0,47–0,54", "igual que el azar"), "R")],
  rep_title="Flujo reproducible", rep=["Cuaderno Colab", "Resultados en Drive", "Código en GitHub", "Archivo en Zenodo"]),
 "en": dict(
  head=["Question", "Data", "Processing", "Analysis", "Result"],
  lanes=[
   ("1", "Do C and L see\nthe same motion?", [("C", "Sentinel-1 (C)", "sat"), ("L", "NISAR (L)", "sat")],
    ("fr", "InSAR harmonization", ["LOS (mm), 0.0008° grid", "Coh ≥ 0.3; ionosphere (L)", "Troposphere: GACOS"]),
    ("ln", "C versus L", ["Profile at 66.95° W", "R², RMSE"]),
    ("≈ 400 mm westward", "Dextral; East R² 0.62"), "L"),
   ("2", "Where is the\nsignal usable?", [("C", "Sentinel-1 (C)", "sat"), ("L", "NISAR (L)", "sat")],
    ("sp", "Coherence", ["Coseismic, per pixel", "ESA WorldCover classes"]),
    ("bx", "By land cover", ["Kruskal–Wallis", "Cliff's δ"]),
    ("L 60% · C 28%", "in forest (coh ≥ 0.3)"), "C"),
   ("3", "What detects\ncollapse?", [("C", "C and L, pre and co", "sat"), ("R", "Reference damage", "bld")],
    ("sp", "Coherence loss", ["ΔCOH = pre − co", "per building (55,069)"]),
    ("roc", "Collapsed vs intact", ["Cliff's δ; AUC"]),
    ("AUC  C 0.57–0.60", "L 0.63–0.66"), "C"),
   ("", "", [("X", "Umbra (X)", "sat"), ("O", "Vantor (optical)", "cam")],
    ("cr", "X-band co-registration", ["Offset corrected:", "100–250 m", "Local CV, shadow, GLCM"]),
    ("roc", "Collapsed vs intact", ["KW, ε², Holm; AUC"]),
    ("AUC  X 0.67–0.70", "only after co-registration"), "X"),
   ("4", "Does deformation\npredict damage?", [("L", "LOS from row 1", "fr"), ("R", "Reference damage", "bld")],
    ("grd", "Gradient and distance", ["|∇LOS|; distance to fault"]),
    ("roc", "Logistic regression", ["Spatial CV", "2 km blocks"]),
    ("AUC 0.47–0.54", "no better than chance"), "R")],
  rep_title="Reproducible workflow", rep=["Colab notebook", "Results on Drive", "Code on GitHub", "Archive on Zenodo"]),
}

W = 7.2
CW = [1.02, 1.30, 1.62, 1.42, 1.38]; G = 0.10; X0 = 0.03
CX = [X0]
for i in range(4):
    CX.append(CX[-1] + CW[i] + G)
RH = 0.66; RG = 0.07; HEAD = 0.26; BAND = 0.36


def chip(ax, x, yc, w, ck, label, icon):
    c = COL[ck]; h = 0.21
    ax.add_patch(FancyBboxPatch((x, yc - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.1", fc="white",
                                ec=tint(c, .3), lw=.8, zorder=3))
    ax.add_patch(Circle((x + 0.12, yc), 0.085, fc=tint(c, .85), ec="none", zorder=4))
    s = 0.2
    if icon == "sat":
        ic_satellite(ax, x + 0.12, yc - 0.01, s, c)
    elif icon == "cam":
        ic_camera(ax, x + 0.12, yc, s, c)
    elif icon == "bld":
        ic_buildings(ax, x + 0.12, yc + 0.01, s, c)
    elif icon == "fr":
        ic_fringes(ax, x + 0.12, yc, s)
    return ax.text(x + 0.24, yc, label, fontsize=7, color=INK, va="center", zorder=5)


def box(ax, x, yt, w, h, c, icon, title, lines):
    ax.add_patch(FancyBboxPatch((x, yt - h), w, h, boxstyle="round,pad=0,rounding_size=0.05", fc="white",
                                ec=tint(c, .35), lw=.8, zorder=3))
    ax.add_patch(Circle((x + 0.2, yt - h / 2), 0.15, fc=tint(c, .88), ec="none", zorder=4))
    s = 0.3
    if icon == "sp":
        ic_speckle(ax, x + 0.2, yt - h / 2, s, c)
    elif icon == "cr":
        ic_coreg(ax, x + 0.2, yt - h / 2, s, c)
    elif icon == "roc":
        ic_roc(ax, x + 0.2, yt - h / 2, s, c)
    else:
        ICONS[icon](ax, x + 0.2, yt - h / 2, s)
    tx = x + 0.41; n = 1 + len(lines); lh = 0.125; y = yt - h / 2 + (n - 1) * lh / 2
    out = [ax.text(tx, y, title, fontsize=7.5, fontweight="bold", color=dark(c, .25), va="center", zorder=5)]
    for s_ in lines:
        y -= lh; out.append(ax.text(tx, y, s_, fontsize=7, color=INK, va="center", zorder=5))
    return out


def arrow(ax, x0, x1, y, c="#8C8C8C"):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle="-|>", mutation_scale=7, lw=1.0, color=c, zorder=2))


def draw(lang):
    D = T[lang]; n = len(D["lanes"])
    H = 0.06 + HEAD + 0.08 + n * RH + (n - 1) * RG + 0.12 + BAND + 0.05
    fig = plt.figure(figsize=(W, H)); ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    fit = []
    yh = H - 0.06 - HEAD / 2
    for i, t in enumerate(D["head"]):
        ax.add_patch(FancyBboxPatch((CX[i], yh - HEAD / 2), CW[i], HEAD, boxstyle="round,pad=0,rounding_size=0.12",
                                    fc="#2F3B45" if i else "#5A6670", ec="none", zorder=1))
        ax.text(CX[i] + CW[i] / 2, yh, t, color="white", fontsize=8, fontweight="bold", ha="center", va="center")
    top = yh - HEAD / 2 - 0.08
    # lane backgrounds: question 3 spans two rows
    spans = [(0, 1), (1, 2), (2, 4), (4, 5)]
    for (a, b), bg in zip(spans, ["#EEF5F2", "#FBF3EC", "#EEF3F9", "#F1F1F1"]):
        yt = top - a * (RH + RG) + RG / 2 * (a > 0) * 0 ; yb = top - b * (RH + RG) + RG
        ax.add_patch(FancyBboxPatch((X0, yb - 0.02), W - 2 * X0, yt - yb + 0.04, boxstyle="round,pad=0,rounding_size=0.06",
                                    fc=bg, ec="none", zorder=0))
    for k, (num, q, chips, proc, ana, res, ck) in enumerate(D["lanes"]):
        yt = top - k * (RH + RG); yc = yt - RH / 2; c = COL[ck]
        if num:
            (a, b) = [s for s in spans if s[0] == k][0]
            ycq = (yt + top - b * (RH + RG) + RG) / 2
            ax.add_patch(Circle((CX[0] + 0.13, ycq), 0.1, fc="#2F3B45", ec="none", zorder=4))
            ax.text(CX[0] + 0.13, ycq, num, color="white", fontsize=7.5, fontweight="bold", ha="center", va="center", zorder=5)
            fit.append((ax.text(CX[0] + 0.28, ycq, q, fontsize=7, color=INK, va="center", linespacing=1.15, zorder=5),
                        CX[0] + CW[0] + G))
        # data chips
        m = len(chips); cg = 0.25
        for j, (bk, lab, ic) in enumerate(chips):
            fit.append((chip(ax, CX[1], yc + (m - 1) * cg / 2 - j * cg, CW[1], bk, lab, ic), CX[1] + CW[1] - 0.03))
        arrow(ax, CX[1] + CW[1] + 0.01, CX[2] - 0.01, yc)
        for t in box(ax, CX[2], yt, CW[2], RH, c, *proc):
            fit.append((t, CX[2] + CW[2] - 0.03))
        arrow(ax, CX[2] + CW[2] + 0.01, CX[3] - 0.01, yc)
        for t in box(ax, CX[3], yt, CW[3], RH, c, *ana):
            fit.append((t, CX[3] + CW[3] - 0.03))
        arrow(ax, CX[3] + CW[3] + 0.01, CX[4] - 0.01, yc, c)
        # result card: filled
        ax.add_patch(FancyBboxPatch((CX[4], yt - RH), CW[4], RH, boxstyle="round,pad=0,rounding_size=0.05", fc=c, ec=c,
                                    lw=.8, zorder=3))
        fit.append((ax.text(CX[4] + 0.1, yc + 0.08, res[0], fontsize=8.5, fontweight="bold", color="white", va="center",
                            zorder=5), CX[4] + CW[4] - 0.03))
        fit.append((ax.text(CX[4] + 0.1, yc - 0.12, res[1], fontsize=7, color="white", va="center", zorder=5),
                    CX[4] + CW[4] - 0.03))
    # reproducibility band
    yb = 0.05; c = COL["T"]
    ax.add_patch(FancyBboxPatch((X0, yb), W - 2 * X0, BAND, boxstyle="round,pad=0,rounding_size=0.06", fc=tint(c, .9),
                                ec=tint(c, .45), lw=.8, zorder=1))
    tt = ax.text(X0 + 0.12, yb + BAND / 2, D["rep_title"], fontsize=8, fontweight="bold", color=dark(c, .2), va="center")
    fig.canvas.draw(); r = fig.canvas.get_renderer(); inv = ax.transData.inverted()
    width = lambda t: (inv.transform([[t.get_window_extent(r).x1, 0]]) - inv.transform([[t.get_window_extent(r).x0, 0]]))[0][0]
    tmp = [ax.text(0, -5, s, fontsize=7) for s in D["rep"]]; fig.canvas.draw()
    ws = [0.36 + width(t) for t in tmp]
    for t in tmp:
        t.remove()
    x_start = X0 + 0.12 + width(tt) + 0.2; aw = 0.2
    gap = max(((W - X0 - 0.12) - x_start - sum(ws) - 3 * aw) / 6, 0.02); x = x_start + gap
    for i, (lab, fn) in enumerate(zip(D["rep"], (ic_notebook, ic_cloud, ic_code, ic_doi))):
        ax.add_patch(Circle((x + 0.14, yb + BAND / 2), 0.13, fc="white", ec=tint(c, .45), lw=.6, zorder=3))
        fn(ax, x + 0.14, yb + BAND / 2, 0.3, c)
        fit.append((ax.text(x + 0.33, yb + BAND / 2, lab, fontsize=7, color=INK, va="center"), W - X0 - 0.05))
        x += ws[i] + gap
        if i < 3:
            arrow(ax, x, x + aw, yb + BAND / 2, c); x += aw + gap
    fig.canvas.draw()
    bad = [(t.get_text(), round(inv.transform([[t.get_window_extent(r).x1, 0]])[0][0] - xm, 3)) for t, xm in fit
           if inv.transform([[t.get_window_extent(r).x1, 0]])[0][0] > xm]
    return fig, bad


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "img"
    out.mkdir(parents=True, exist_ok=True)
    for lang in ("es", "en"):
        fig, bad = draw(lang)
        for ext in ("png", "pdf", "eps"):
            fig.savefig(out / f"flujo_metodologia_{lang}.{ext}", dpi=400)
        fig.savefig(out / f"flujo_metodologia_{lang}.tiff", dpi=400, pil_kwargs={"compression": "tiff_lzw"})
        print(lang, "texto fuera de su caja:" if bad else "ok", bad or "")
        plt.close(fig)
