# -*- coding: utf-8 -*-
"""
MANUSCRITO EN WORD CON EL FORMATO DE SRL (español e inglés) / SRL-formatted Word manuscript (Spanish and English)
================================================================================================================
Lee manuscrito_SRL_{es,en}.md, las tablas y las figuras definitivas de <RAIZ>/06_articulo (src/paquete_articulo.py) y escribe
<RAIZ>/06_articulo/manuscrito/SRL_manuscrito_{es,en}.docx con el formato de envío de Seismological Research Letters:
carta (8,5 × 11 in), márgenes de 1 in, Times New Roman 12 pt, doble espacio, numeración de líneas continua, números de página,
tablas tras las referencias y cada figura en su propia página con su pie.
Los .docx NO van a GitHub: la Fig. 9 contiene imágenes Vantor (CC BY-NC 4.0).

  python manuscrito/hacer_word.py --raiz "D:\\Mi unidad\\InSAR_LaGuaira_Resultados\\GUAIRA-SAR"
"""
import argparse
import io
import re
import sys
from pathlib import Path

import pandas as pd
from PIL import Image
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass
AQUI = Path(__file__).resolve().parent
Image.MAX_IMAGE_PIXELS = None

FIGS = ["Fig01_ubicacion", "Fig02_datos_cobertura", "Fig03_franjas", "Fig04_LOS_C_vs_L", "Fig05_este_vertical", "Fig06_perfil",
        "Fig07_coherencia_cobertura", "Fig08_perdida_coherencia", "Fig09_banda_X_compuesta", "Fig10_danio_deformacion"]
TXT = {
    "es": dict(tablas="Tablas", figuras="Figuras", tabla="Tabla", figura="Figura", pies="## Pies de figura", refs="## Referencias",
               t1="Pares interferométricos cosísmicos utilizados. Las imágenes Umbra (banda X) y Vantor (ópticas) se describen en el texto.",
               t2="Procesamiento y referencia de cada producto interferométrico. Desfase: valor restado para referir al campo lejano "
                  "(mediana de los píxeles a más de 20 km de las fallas activas); coherencia: porcentaje de píxeles de tierra con "
                  "coherencia ≥ 0,3 (no disponible para los productos de UCSD).",
               t3="Detección de daño por banda: δ de Cliff de edificios destruidos frente a sin daño (IC 95 % por bootstrap), AUC de "
                  "separación y δ de edificios dañados frente a sin daño. Banda X: los dos índices que más separan en cada escena, "
                  "con la imagen co-registrada; p de Kruskal–Wallis (corregido por Holm en banda X).",
               c1=["Sensor", "Banda", "Dirección", "Pasada", "Fecha 1", "Fecha 2", "Δt (días)", "Días tras el sismo", "Fuente"],
               c2=["Sensor", "Pasada", "Ionosfera", "Desfase (mm)", "Coherencia ≥ 0,3 (%)"],
               c3=["Banda", "Sensor / geometría", "Métrica", "n destr. / dañ. / sin", "δ destruido", "IC 95 %", "AUC", "δ dañado", "p"],
               propio="propio", ucsd="UCSD (externo)"),
    "en": dict(tablas="Tables", figuras="Figures", tabla="Table", figura="Figure", pies="## Figure Captions", refs="## References",
               t1="Coseismic interferometric pairs used. The Umbra (X-band) and Vantor (optical) images are described in the text.",
               t2="Processing and referencing of each interferometric product. Offset: value subtracted to reference to the far field "
                  "(median of pixels more than 20 km from active faults); coherence: percentage of land pixels with coherence ≥ 0.3 "
                  "(not available for UCSD products).",
               t3="Damage detection by band: Cliff's δ of destroyed versus undamaged buildings (95% bootstrap confidence interval), "
                  "separation AUC, and δ of damaged versus undamaged buildings. X-band: the two indices that best separate the classes "
                  "in each scene, with the co-registered image; Kruskal–Wallis p (Holm-corrected for X-band).",
               c1=["Sensor", "Band", "Direction", "Track", "Date 1", "Date 2", "Δt (days)", "Days after earthquake", "Source"],
               c2=["Sensor", "Track", "Ionosphere", "Offset (mm)", "Coherence ≥ 0.3 (%)"],
               c3=["Band", "Sensor / geometry", "Metric", "n destr. / dam. / undam.", "δ destroyed", "95% CI", "AUC", "δ damaged", "p"],
               propio="this study", ucsd="UCSD (external)"),
}
IONO_EN = {"no aplica (banda C); troposfera sin corregir": "not applicable (C-band); troposphere not corrected",
           "corregida (división espectral, GUNW)": "corrected (split spectrum, GUNW)",
           "NO corregida (UCSD)": "NOT corrected (UCSD)", "corregida (UCSD, frecuencias A y B)": "corrected (UCSD, frequencies A and B)"}


# ---------------------------------------------------------------- formato / formatting helpers
def _campo(par, instr):
    """Campo de Word (p. ej. PAGE) / Word field."""
    r = par.add_run()
    for tipo, txt in (("begin", None), (None, instr), ("separate", None), (None, "1"), ("end", None)):
        if tipo:
            e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), tipo); r._r.append(e)
        elif txt == "1":
            t = OxmlElement("w:t"); t.text = "1"; r._r.append(t)
        else:
            e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = f" {txt} "; r._r.append(e)


def _numerar_lineas(seccion):
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), "1"); ln.set(qn("w:restart"), "continuous"); ln.set(qn("w:distance"), "360")
    seccion._sectPr.append(ln)


def _texto(par, s, cursiva_base=False):
    """Añade texto con **negrita** y *cursiva* de Markdown / adds runs with Markdown bold and italics."""
    for trozo in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", s):
        if not trozo:
            continue
        if trozo.startswith("**"):
            r = par.add_run(trozo[2:-2]); r.bold = True
        elif trozo.startswith("*"):
            r = par.add_run(trozo[1:-1]); r.italic = not cursiva_base
        else:
            r = par.add_run(trozo); r.italic = cursiva_base
    return par


ROMPER = [False]


def _salto(doc):
    """El siguiente párrafo empieza página (sin párrafos vacíos que dejen hojas en blanco) / next paragraph starts a page."""
    ROMPER[0] = True


def _par(doc, **kw):
    p = doc.add_paragraph(**kw)
    if ROMPER[0]:
        p.paragraph_format.page_break_before = True; ROMPER[0] = False
    return p


def _tabla(doc, num, titulo, cab, filas, tam=8, anchos=None):
    p = _par(doc); _texto(p, f"**{TX['tabla']} {num}.** {titulo}")
    t = doc.add_table(rows=1, cols=len(cab)); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for c, h in zip(t.rows[0].cells, cab):
        c.text = ""; r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(tam)
    for f in filas:
        celdas = t.add_row().cells
        for c, v in zip(celdas, f):
            c.text = ""; r = c.paragraphs[0].add_run(str(v)); r.font.size = Pt(tam)
    for fila in t.rows:
        for j, c in enumerate(fila.cells):
            pf = c.paragraphs[0].paragraph_format; pf.line_spacing = 1.0; pf.space_after = Pt(0)
            if anchos:
                c.width = Inches(anchos[j])
    _salto(doc)


# ---------------------------------------------------------------- documento / document
def hacer(idi, raiz, salida):
    global TX
    TX = TXT[idi]
    md = (AQUI / f"manuscrito_SRL_{idi}.md").read_text(encoding="utf-8")
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    cuerpo, pies = md.split(TX["pies"])
    pies_fig = [l.strip() for l in pies.strip().splitlines() if l.strip().startswith("**")]

    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, m, Inches(1))
    _numerar_lineas(sec)
    st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    st.paragraph_format.line_spacing = 2.0; st.paragraph_format.space_after = Pt(0)
    pie = sec.footer.paragraphs[0]; pie.alignment = WD_ALIGN_PARAGRAPH.CENTER; _campo(pie, "PAGE")

    en_refs = False
    for linea in cuerpo.splitlines():
        l = linea.rstrip()
        if not l.strip():
            continue
        if l.startswith("# "):
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = p.add_run(l[2:]); r.bold = True; r.font.size = Pt(14)
        elif l.startswith("## "):
            en_refs = l.startswith(TX["refs"])
            if l[3:].startswith(("Resumen", "Abstract")):
                _salto(doc)                                              # el resumen empieza página / abstract on a new page
            if en_refs:
                _salto(doc)
            p = _par(doc); r = p.add_run(l[3:]); r.bold = True
            p.paragraph_format.keep_with_next = True; p.paragraph_format.space_before = Pt(12)
        elif l.startswith("### "):
            p = doc.add_paragraph(); r = p.add_run(l[4:]); r.bold = True; r.italic = True
            p.paragraph_format.keep_with_next = True
        elif l.startswith(("**Authors:**", "**Autores:**")):           # «*» = autor de correspondencia, no cursiva
            p = doc.add_paragraph(); r = p.add_run(l.split("**")[1]); r.bold = True; p.add_run(l.split("**", 2)[2])
        elif l.startswith("- "):
            p = doc.add_paragraph(style="List Bullet"); _texto(p, l[2:])
        elif en_refs and l.startswith("*") and l.endswith("*") and not l.startswith("**"):
            p = doc.add_paragraph(); _texto(p, l, cursiva_base=False)     # nota sobre el estilo de referencias
        else:
            p = doc.add_paragraph(); _texto(p, l.strip())
            if en_refs:                                                  # sangría francesa / hanging indent
                p.paragraph_format.left_indent = Inches(0.5); p.paragraph_format.first_line_indent = Inches(-0.5)
            elif not l.startswith("**"):
                p.paragraph_format.first_line_indent = Inches(0.5)

    # ---- tablas / tables
    _salto(doc)
    T = f"{raiz}/06_articulo/tablas"
    t1 = pd.read_csv(f"{T}/Tabla1_datos_es.csv")
    filas = [[r.sensor, r.banda, r["dirección"], r.track + ("" if "UCSD" in r.sensor else " " + r.producto.split("_")[2] if r.producto.startswith("NISAR") else ""),
              r.fecha_ref, r.fecha_sec, r.linea_base_dias, r["días tras el sismo"],
              TX["propio"] if r["fuente de datos"] == "propio" else TX["ucsd"]] for _, r in t1.iterrows()]
    _tabla(doc, 1, TX["t1"], TX["c1"], filas, 8, [1.0, 0.45, 0.65, 0.8, 0.85, 0.85, 0.5, 0.7, 0.7])
    t2 = pd.read_csv(f"{T}/Tabla2_procesamiento_es.csv")
    filas = [[r.sensor, r.track + (" " + r.producto.split("_")[2] if r.producto.startswith("NISAR") else ""),
              r.ionosfera if idi == "es" else IONO_EN.get(r.ionosfera, r.ionosfera),
              f"{r.offset_referencia_mm:.1f}".replace(".", "," if idi == "es" else "."),
              "—" if pd.isna(r.coh_ge_umbral_pct) else f"{r.coh_ge_umbral_pct:.1f}".replace(".", "," if idi == "es" else ".")]
             for _, r in t2.iterrows()]
    _tabla(doc, 2, TX["t2"], TX["c2"], filas, 8, [1.1, 0.9, 2.6, 0.9, 1.0])
    t3 = pd.read_csv(f"{T}/Tabla3_deteccion_danio_{idi}.csv")
    c = t3.columns
    dec = (lambda v: f"{v:+.2f}".replace(".", ",")) if idi == "es" else (lambda v: f"{v:+.2f}")
    filas = [[r[c[0]], r[c[1]], r[c[2]], f"{r[c[3]]} / {r[c[4]]} / {r[c[5]]}", dec(r[c[6]]),
              r[c[7]].replace(".", ",").replace(", ", "; ") if idi == "es" else r[c[7]],
              f"{r[c[8]]:.2f}".replace(".", "," if idi == "es" else "."), dec(r[c[10]]),
              "< 0,001" if (idi == "es" and r[c[11]] < 1e-3) else "< 0.001" if r[c[11]] < 1e-3
              else f"{r[c[11]]:.3f}".replace(".", "," if idi == "es" else ".")] for _, r in t3.iterrows()]
    _tabla(doc, 3, TX["t3"], TX["c3"], filas, 8, [0.45, 1.3, 1.2, 1.0, 0.65, 0.85, 0.45, 0.6, 0.55])

    # ---- pies y figuras / captions and figures
    p = _par(doc); r = p.add_run(TX["pies"][3:]); r.bold = True
    for pf in pies_fig:
        _texto(doc.add_paragraph(), pf)
    F = f"{raiz}/06_articulo/figuras"
    for i, (nom, pf) in enumerate(zip(FIGS, pies_fig), 1):
        _salto(doc)
        im = Image.open(f"{F}/{nom}_{idi}.png").convert("RGB")
        if im.width > 2400:
            im = im.resize((2400, round(im.height * 2400 / im.width)), Image.LANCZOS)
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=92, dpi=(300, 300)); buf.seek(0)
        ancho = 6.5 if im.height / im.width <= 1.25 else 6.5 * 1.25 * im.width / im.height   # cabe en la página / fits page
        p = _par(doc); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        p.add_run().add_picture(buf, width=Inches(min(6.5, ancho)))
        q = doc.add_paragraph(); q.paragraph_format.line_spacing = 1.0; _texto(q, pf)
    salida.mkdir(parents=True, exist_ok=True)
    out = salida / f"SRL_manuscrito_{idi}.docx"
    doc.save(out)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", default=r"D:\Mi unidad\InSAR_LaGuaira_Resultados\GUAIRA-SAR")
    ap.add_argument("--salida", default=None, help="carpeta de salida (por defecto <raiz>/06_articulo/manuscrito)")
    a = ap.parse_args()
    sal = Path(a.salida) if a.salida else Path(a.raiz) / "06_articulo" / "manuscrito"
    for idi in ("es", "en"):
        o = hacer(idi, a.raiz, sal)
        print(f"✅ {o}  ({o.stat().st_size / 1e6:.1f} MB)")
