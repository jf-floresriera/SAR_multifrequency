# -*- coding: utf-8 -*-
"""
Bosquejo del flujo metodológico (estilo BioRender, dibujado con código, sin IA generativa) / Methodology workflow sketch
  python docs/hacer_bosquejo_flujo.py   →  docs/img/flujo_metodologia_{es,en}.{png,pdf}
Cifras tomadas del manuscrito (manuscrito/manuscrito_SRL_{es,en}.md). / Numbers taken from the manuscript.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon, Rectangle, Circle

AQUI = os.path.dirname(os.path.abspath(__file__))
COL = {"C": "#D55E00", "L": "#009E73", "X": "#0072B2", "O": "#7B3294", "D": "#6B6B6B", "R": "#1D7874"}
CLARO = {"C": "#FBE3D6", "L": "#D5F0E6", "X": "#D6E6F4", "O": "#EADCF2", "D": "#ECECEC", "R": "#D8EEEC"}

T = {
 "es": dict(
   cols=["1 · Datos abiertos", "2 · Procesamiento", "3 · Análisis", "4 · Resultados"],
   datos=[("C", "Banda C · Sentinel-1", "λ 5,55 cm · 2 pares cosísmicos (7 d)\n+ 2 pares previos · ASF HyP3"),
          ("L", "Banda L · NISAR", "λ 23,8 cm · 4 pasadas GUNW (12 d)\n+ 3 pares previos · ref.: UCSD"),
          ("X", "Banda X · Umbra", "λ 3,1 cm · 2 spotlight GEC, 0,31 m\n48° izq. (30-jun) · 27° der. (2-jul)"),
          ("O", "Óptico · Vantor", "0,42–0,48 m · antes 21-mar\ny después 29-jun-2026"),
          ("D", "Daño de referencia", "HOTOSM + Copernicus EMS (EMSR884)\n55 069 edificios · 3 clases")],
   proc=[("L", "Armonización InSAR (C y L)", "LOS en mm (+ hacia el satélite)\ngrilla común 0,0008° · coh ≥ 0,3\nreferencia > 20 km de fallas (GEM)\nionosfera NISAR (división espectral)\nrecorte del borde de 162A (10 km)\nmosaicos (MAD ≤ 40 mm)\nEste–Vertical (asc. + desc., Norte = 0)"),
         ("C", "Coherencia y ΔCOH", "ESA WorldCover · ΔCOH = coh pre − coh co\nmuestreado en cada edificio"),
         ("X", "Co-registro e índices X", "desfase manual a 0,35 m (100–250 m)\nfiltro de Lee · CV local · sombra ·\nbrillo · textura GLCM")],
   anal=[("L", "C frente a L", "perfil N–S 66,95° O · R², RMSE\ncomparación con UCSD"),
         ("C", "Coherencia × cobertura", "Kruskal–Wallis · δ de Cliff"),
         ("X", "Detección de daño", "Kruskal–Wallis · ε² · Holm\nδ de Cliff (bootstrap) · AUC"),
         ("D", "Daño frente a deformación", "|∇LOS| (mediana de pasadas)\ndistancia a la falla · regresión logística\nvalidación cruzada espacial (2 km)")],
   res=[("L", "Desplazamiento", "C ≈ L en el perfil costero\nEste R² = 0,57 · Vertical R² = 0,21"),
        ("C", "Coherencia en bosque", "L 60 % frente a C 28 % (coh ≥ 0,3)"),
        ("X", "Separación del colapso (AUC)", "C 0,57–0,60 · L 0,63–0,66\nX 0,67–0,70 (solo co-registrado)"),
        ("D", "Daño y deformación", "AUC 0,47–0,53: la deformación\nno predice el daño por edificio")],
   repro=["Cuaderno Colab\nP(\"id\")", "Google Drive\n06_articulo", "GitHub\ncódigo", "Zenodo\nDOI"],
   repro_t="Reproducible de extremo a extremo"),
 "en": dict(
   cols=["1 · Open data", "2 · Processing", "3 · Analysis", "4 · Results"],
   datos=[("C", "C-band · Sentinel-1", "λ 5.55 cm · 2 coseismic pairs (7 d)\n+ 2 pre-event pairs · ASF HyP3"),
          ("L", "L-band · NISAR", "λ 23.8 cm · 4 GUNW tracks (12 d)\n+ 3 pre-event pairs · ref.: UCSD"),
          ("X", "X-band · Umbra", "λ 3.1 cm · 2 spotlight GEC, 0.31 m\n48° left (30 Jun) · 27° right (2 Jul)"),
          ("O", "Optical · Vantor", "0.42–0.48 m · before 21 Mar\nand after 29 Jun 2026"),
          ("D", "Reference damage", "HOTOSM + Copernicus EMS (EMSR884)\n55,069 buildings · 3 classes")],
   proc=[("L", "InSAR harmonization (C and L)", "LOS in mm (+ toward the satellite)\ncommon 0.0008° grid · coh ≥ 0.3\nreference > 20 km from faults (GEM)\nNISAR ionosphere (split spectrum)\n162A edge trim (10 km)\nmosaics (MAD ≤ 40 mm)\nEast–Up (asc. + desc., North = 0)"),
         ("C", "Coherence and ΔCOH", "ESA WorldCover · ΔCOH = coh pre − coh co\nsampled at each building"),
         ("X", "X-band co-registration + indices", "manual offset at 0.35 m (100–250 m)\nLee filter · local CV · shadow ·\nbright · GLCM texture")],
   anal=[("L", "C versus L", "N–S profile 66.95° W · R², RMSE\ncomparison with UCSD"),
         ("C", "Coherence × land cover", "Kruskal–Wallis · Cliff's δ"),
         ("X", "Damage detection", "Kruskal–Wallis · ε² · Holm\nCliff's δ (bootstrap) · AUC"),
         ("D", "Damage versus deformation", "|∇LOS| (median of tracks)\nfault distance · logistic regression\nspatial cross-validation (2 km)")],
   res=[("L", "Displacement", "C ≈ L along the coastal profile\nEast R² = 0.57 · Up R² = 0.21"),
        ("C", "Coherence over forest", "L 60% versus C 28% (coh ≥ 0.3)"),
        ("X", "Collapse separation (AUC)", "C 0.57–0.60 · L 0.63–0.66\nX 0.67–0.70 (co-registered only)"),
        ("D", "Damage and deformation", "AUC 0.47–0.53: deformation does\nnot predict building damage")],
   repro=["Colab notebook\nP(\"id\")", "Google Drive\n06_articulo", "GitHub\ncode", "Zenodo\nDOI"],
   repro_t="End-to-end reproducible"),
}


def icono(ax, tipo, x, y, c, e=2.6):
    """Íconos simples tipo BioRender (e = escala) / simple BioRender-like icons (e = scale)."""
    R_ = lambda a, b, w, h, **k: Rectangle((x + a * e, y + b * e), w * e, h * e, **k)
    if tipo in "CLX":                                                   # satélite / satellite
        y = y + 0.03 * e
        ax.add_patch(R_(-0.035, -0.03, 0.07, 0.06, fc=c, ec="none", zorder=4))
        for a in (-0.115, 0.045):
            ax.add_patch(R_(a, -0.022, 0.07, 0.044, fc="white", ec=c, lw=1.4, zorder=4))
            for j in range(1, 3):
                ax.plot([x + (a + 0.07 * j / 3) * e] * 2, [y - 0.022 * e, y + 0.022 * e], color=c, lw=0.8, zorder=5)
        for k in range(3):                                              # ondas de radar / radar waves
            ax.add_patch(matplotlib.patches.Arc((x, y - 0.03 * e), (0.06 + 0.045 * k) * e, (0.05 + 0.04 * k) * e, theta1=200, theta2=340,
                                                color=c, lw=1.5, alpha=0.9 - 0.25 * k, zorder=4))
    elif tipo == "O":                                                   # cámara / camera
        ax.add_patch(FancyBboxPatch((x - 0.08 * e, y - 0.05 * e), 0.16 * e, 0.10 * e, boxstyle="round,pad=0,rounding_size=0.05", fc=c, ec="none", zorder=4))
        ax.add_patch(R_(-0.03, 0.05, 0.05, 0.02, fc=c, ec="none", zorder=4))
        ax.add_patch(Circle((x, y), 0.034 * e, fc="white", ec="none", zorder=5)); ax.add_patch(Circle((x, y), 0.02 * e, fc=c, zorder=6))
    elif tipo == "D":                                                   # edificios / buildings
        for dx, h in ((-0.07, 0.09), (-0.02, 0.13), (0.035, 0.07)):
            ax.add_patch(R_(dx, -0.06, 0.045, h, fc=c, ec="white", lw=0.8, zorder=4))
            for yy in range(1, int(h / 0.03)):
                ax.add_patch(R_(dx + 0.012, -0.06 + yy * 0.028, 0.02, 0.012, fc="white", ec="none", zorder=5))
        ax.add_patch(Polygon([[x + 0.035 * e, y + 0.01 * e], [x + 0.085 * e, y - 0.06 * e], [x + 0.035 * e, y - 0.06 * e]], fc="white", zorder=6))


def tarjeta(ax, x, y, w, h, k, tit, cuerpo, ic=True, tam=7.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.06", fc=CLARO[k], ec=COL[k], lw=1.3, zorder=2))
    ax.add_patch(FancyBboxPatch((x, y + h - 0.16), w, 0.16, boxstyle="round,pad=0,rounding_size=0.06", fc=COL[k], ec=COL[k], lw=1.3, zorder=3))
    ax.text(x + 0.08, y + h - 0.08, tit, color="white", fontsize=8.2, fontweight="bold", va="center", zorder=5)
    dx = 0.0
    if ic:
        icono(ax, k, x + 0.32, y + (h - 0.16) / 2, COL[k]); dx = 0.62
    ax.text(x + 0.08 + dx, y + (h - 0.16) / 2, cuerpo, fontsize=tam, va="center", color="#222222", linespacing=1.35, zorder=5)
    return (x, y, w, h)


def flecha(ax, a, b, c="#9A9A9A"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>,head_length=6,head_width=3.5", color=c, lw=1.4,
                                 connectionstyle="arc3,rad=0.0", zorder=1, shrinkA=2, shrinkB=2))


def dibujar(idi):
    t = T[idi]
    fig, ax = plt.subplots(figsize=(13.5, 7.6))
    ax.set_xlim(0, 13.5); ax.set_ylim(0, 7.6); ax.axis("off")
    X0 = [0.15, 3.75, 7.15, 10.45]; W = [3.05, 2.95, 2.85, 2.9]
    for x, w, c in zip(X0, W, t["cols"]):
        ax.text(x + w / 2, 7.4, c, ha="center", va="center", fontsize=11, fontweight="bold", color="#13315C")
    # datos
    D = []
    for i, (k, tit, cu) in enumerate(t["datos"]):
        D.append(tarjeta(ax, X0[0], 6.0 - i * 1.28, W[0], 1.12, k, tit, cu))
    # procesamiento
    alt = [2.40, 1.12, 2.22]; ys = [4.72, 3.36, 0.88]                   # alineadas con los datos que las alimentan
    P_ = [tarjeta(ax, X0[1], y, W[1], h, k, tit, cu, ic=False, tam=7.0) for (k, tit, cu), y, h in zip(t["proc"], ys, alt)]
    A_ = [tarjeta(ax, X0[2], 6.0 - i * 1.5, W[2], 1.25, k, tit, cu, ic=False, tam=7.0) for i, (k, tit, cu) in enumerate(t["anal"])]
    R_ = [tarjeta(ax, X0[3], 6.0 - i * 1.5, W[3], 1.25, k, tit, cu, ic=False, tam=7.4) for i, (k, tit, cu) in enumerate(t["res"])]
    der = lambda b, f=0.5: (b[0] + b[2], b[1] + b[3] * f)
    izq = lambda b, f=0.5: (b[0], b[1] + b[3] * f)
    # datos → procesamiento
    flecha(ax, der(D[0]), izq(P_[0], 0.77)); flecha(ax, der(D[1]), izq(P_[0], 0.23))
    flecha(ax, der(D[1], 0.15), izq(P_[1], 0.65)); flecha(ax, der(D[2], 0.85), izq(P_[1], 0.35))
    flecha(ax, der(D[2], 0.4), izq(P_[2], 0.8)); flecha(ax, der(D[3]), izq(P_[2], 0.5))
    flecha(ax, der(D[4]), izq(P_[2], 0.23), COL["D"])               # edificios de referencia / reference buildings
    # procesamiento → análisis
    flecha(ax, der(P_[0], 0.8), izq(A_[0])); flecha(ax, der(P_[1], 0.6), izq(A_[1], 0.4))
    flecha(ax, der(P_[1], 0.3), izq(A_[2], 0.75)); flecha(ax, der(P_[2], 0.8), izq(A_[2], 0.35))
    flecha(ax, der(P_[0], 0.2), izq(A_[3], 0.8)); flecha(ax, der(P_[2], 0.3), izq(A_[3], 0.35), COL["D"])
    # análisis → resultados
    for a, r in zip(A_, R_):
        flecha(ax, der(a), izq(r))
    # franja de reproducibilidad / reproducibility band
    ax.add_patch(FancyBboxPatch((0.15, 0.12), 13.2, 0.72, boxstyle="round,pad=0,rounding_size=0.12", fc=CLARO["R"], ec=COL["R"], lw=1.3))
    ax.text(0.4, 0.48, t["repro_t"], fontsize=9.5, fontweight="bold", color=COL["R"], va="center")
    xs = [4.3, 6.55, 8.8, 11.05]
    for i, (x, s) in enumerate(zip(xs, t["repro"])):
        ax.add_patch(FancyBboxPatch((x, 0.22), 1.9, 0.52, boxstyle="round,pad=0,rounding_size=0.1", fc="white", ec=COL["R"], lw=1.1))
        ax.text(x + 0.95, 0.48, s, ha="center", va="center", fontsize=7.6, color="#13315C", linespacing=1.2)
        if i:
            flecha(ax, (xs[i - 1] + 1.9, 0.48), (x, 0.48), COL["R"])
    fig.subplots_adjust(0.005, 0.005, 0.995, 0.995)
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(AQUI, "img", f"flujo_metodologia_{idi}.{ext}"), dpi=200 if ext == "png" else None)
    plt.close(fig)
    print(os.path.join("docs", "img", f"flujo_metodologia_{idi}.png"))


if __name__ == "__main__":
    for idi in ("es", "en"):
        dibujar(idi)
