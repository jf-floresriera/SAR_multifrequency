# -*- coding: utf-8 -*-
"""
MAQUETA PEDAGÓGICA A DOS COLUMNAS (no es el formato de envío) / Two-column teaching mock-up (not the submission format)
====================================================================================================================
Muestra cómo se vería el artículo ya diagramado, a dos columnas, con figuras y tablas cerca de su primera mención. Es solo una
herramienta de presentación: SRL recibe el manuscrito a una columna y doble espacio (hacer_word.py) y la revista hace la
diagramación final. La maqueta NO copia el diseño, logotipos ni textos de ningún artículo publicado y lleva en cada página la
marca «maqueta pedagógica · no publicada».
Shows how the article could look once typeset (two columns, figures and tables near first mention). Teaching aid only: SRL
receives the single-column, double-spaced manuscript (hacer_word.py) and does the final layout. No journal logos or layouts are
copied; every page is marked "teaching mock-up · not published".

  python manuscrito/hacer_maqueta.py --raiz "D:\\Mi unidad\\InSAR_LaGuaira_Resultados\\GUAIRA-SAR"
Salida / output: <raiz>/06_articulo/manuscrito/maqueta/SRL_maqueta_2col_{es,en}.docx (PDF: abrir en Word y exportar)
"""
import argparse
import io
import re
from pathlib import Path

from PIL import Image
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

import hacer_word as _hw
import ecuaciones as _ec
from hacer_word import AQUI, FIGS, FIGS_S, PIES_S, TIT_S, TXT, _alt_imagen, _campo, _pies_y_alt, _tablas_datos, _texto

AZUL = RGBColor(0x1F, 0x3A, 0x5F)
GRIS = RGBColor(0x55, 0x55, 0x55)
ANCHO = 7.0                                                    # ancho útil (carta con márgenes de 0,75 in) / text width
MARCA = {"es": "Maqueta pedagógica de diagramación · no publicada · preparada para envío a Seismological Research Letters",
         "en": "Teaching layout mock-up · not published · prepared for submission to Seismological Research Letters"}
PIE = {"es": "Flores-Riera y Lizarazo · De la falla a la fachada: doblete sísmico de Venezuela de 2026",
       "en": "Flores-Riera and Lizarazo · From fault to façade: the 2026 Venezuela earthquake doublet"}
NOTA = {"es": "Documento de trabajo con una diagramación de ejemplo para presentación académica. No es una publicación de la "
              "revista; la versión de envío es el manuscrito a una columna.",
        "en": "Working document with an example layout for academic presentation. It is not a journal publication; the "
              "submission version is the single-column manuscript."}


def _columnas(sec, n, espacio=0.25):
    cols = sec._sectPr.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols"); sec._sectPr.append(cols)
    cols.set(qn("w:num"), str(n)); cols.set(qn("w:space"), str(int(espacio * 1440)))


def _seccion(doc, n):
    s = doc.add_section(WD_SECTION.CONTINUOUS); _columnas(s, n); return s


def _sombra(celda, color="EEF2F7"):
    tcPr = celda._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), color); tcPr.append(sh)


def _par(doc, texto="", tam=9.5, negrita=False, alin=None, sangria=0.0, antes=0, despues=2, color=None, cursiva=False):
    p = doc.add_paragraph(); pf = p.paragraph_format
    pf.space_before = Pt(antes); pf.space_after = Pt(despues); pf.line_spacing = 1.0
    if sangria:
        pf.first_line_indent = Inches(sangria)
    if alin is not None:
        p.alignment = alin
    if texto:
        _texto(p, texto)
        for r in p.runs:
            r.font.size = Pt(tam); r.bold = r.bold or negrita; r.italic = r.italic or cursiva
            if color is not None:
                r.font.color.rgb = color
    return p


def _figura(doc, idi, raiz, n, pie, alt):
    _seccion(doc, 1)
    im = Image.open(f"{raiz}/06_articulo/figuras/{FIGS[n - 1]}_{idi}.png").convert("RGB")
    if im.width > 2400:
        im = im.resize((2400, round(im.height * 2400 / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=90, dpi=(300, 300)); buf.seek(0)
    ancho = min(ANCHO, 6.2 * im.width / im.height)                 # alto ≤ 6,2 in / height ≤ 6.2 in
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6); p.paragraph_format.keep_with_next = True
    _alt_imagen(p.add_run().add_picture(buf, width=Inches(ancho)), alt)
    q = _par(doc, pie, tam=8, alin=WD_ALIGN_PARAGRAPH.JUSTIFY, despues=8)
    _seccion(doc, 2)


def _tabla(doc, idi, num, tit, cab, filas, anchos):
    _seccion(doc, 1)
    _par(doc, f"**{TXT[idi]['tabla']} {num}.** {tit}", tam=8, alin=WD_ALIGN_PARAGRAPH.JUSTIFY, antes=6, despues=3)
    t = doc.add_table(rows=1, cols=len(cab)); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.style = "Table Grid"
    esc = ANCHO / sum(anchos)
    for c, h in zip(t.rows[0].cells, cab):
        c.text = ""; r = c.paragraphs[0].add_run(h); r.bold = True; r.font.size = Pt(7); _sombra(c, "DCE3EC")
    for f in filas:
        for c, v in zip(t.add_row().cells, f):
            c.text = ""; r = c.paragraphs[0].add_run(str(v)); r.font.size = Pt(7)
    for fila in t.rows:
        for j, c in enumerate(fila.cells):
            c.width = Inches(anchos[j] * esc)
            pf = c.paragraphs[0].paragraph_format; pf.space_after = Pt(0); pf.line_spacing = 1.0
    _par(doc, "", despues=4)
    _seccion(doc, 2)


def _menciones(texto, patron):
    nums = []
    for m in re.finditer(patron, texto):
        for d in re.findall(r"\d+", re.split(r"[;)]", m.group(1))[0]):
            if d not in nums:
                nums.append(d)
    return [int(d) for d in nums]


def hacer(idi, raiz, salida):
    md = (AQUI / f"manuscrito_SRL_{idi}.md").read_text(encoding="utf-8")
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    cuerpo, pies = md.split(TXT[idi]["pies"])
    pies_fig, alts = _pies_y_alt(pies)
    correo = _hw._leer_correo(raiz)
    if correo:
        cuerpo = cuerpo.replace("[correo]", correo).replace("[e-mail]", correo)
    tablas = {t[0]: t for t in _tablas_datos(idi, raiz)}
    pat_f = r"Fig(?:s?\.|uras?|ures?)\s+((?:\d+[a-z]?(?:\s*(?:,|–|-|y|and|e)\s*)?)+)"
    pat_t = r"Tab(?:las?|les?)\s+((?:\d+(?:\s*(?:,|–|-|y|and)\s*)?)+)"

    doc = Document(); sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    for m in ("left_margin", "right_margin"):
        setattr(sec, m, Inches(0.75))
    sec.top_margin, sec.bottom_margin = Inches(0.8), Inches(0.7)
    st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(9.5)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    h = sec.header.paragraphs[0]; h.text = ""
    r = h.add_run(MARCA[idi] + "   ·   "); r.font.size = Pt(7); r.font.color.rgb = GRIS; r.italic = True
    _campo(h, "PAGE"); h.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for rr in h.runs:
        rr.font.size = Pt(7)
    f = sec.footer.paragraphs[0]; r = f.add_run(PIE[idi]); r.font.size = Pt(7); r.font.color.rgb = GRIS
    f.alignment = WD_ALIGN_PARAGRAPH.LEFT

    lineas = [l.rstrip() for l in cuerpo.splitlines() if l.strip()]
    # ---- bloque de título a una columna / one-column title block
    titulo = next(l[2:] for l in lineas if l.startswith("# "))
    autores = next(l for l in lineas if l.startswith(("**Authors:**", "**Autores:**")))
    conflicto = next(l for l in lineas if l.startswith(("**Declaration of Competing", "**Conflictos")))
    _par(doc, "ARTÍCULO" if idi == "es" else "ARTICLE", tam=8, negrita=True, color=AZUL, despues=4)
    _par(doc, titulo, tam=16, negrita=True, color=AZUL, despues=6)
    txt = autores.split("**", 2)[2].strip()
    nombres, resto = txt.split(" · ", 1)
    nombres = re.sub(r"\s*\(ORCID: https://orcid.org/[\d-]+X?\)", "", nombres)
    _par(doc, nombres, tam=10.5, negrita=True, despues=2)
    for trozo in resto.split(" · "):
        for sub in trozo.split("; "):                                    # correo y dirección en líneas aparte
            _par(doc, sub, tam=7.5, color=GRIS, despues=0)
    orc = re.findall(r"([A-ZÁÉÍÓÚ][\w\-áéíóúñ ]+?)[¹*]+\s*\(ORCID: (https://orcid.org/[\d-]+X?)\)", txt)
    _par(doc, "ORCID: " + "; ".join(f"{n.strip()} {u}" for n, u in orc), tam=7.5, color=GRIS, despues=6)
    i0 = next(k for k, l in enumerate(lineas) if l.startswith("## "))
    i1 = next(k for k, l in enumerate(lineas) if k > i0 and l.startswith("## "))
    t = doc.add_table(rows=1, cols=1); c = t.rows[0].cells[0]; _sombra(c); c.width = Inches(ANCHO)
    p = c.paragraphs[0]; r = p.add_run(lineas[i0][3:].upper()); r.bold = True; r.font.size = Pt(8.5); r.font.color.rgb = AZUL
    for l in lineas[i0 + 1:i1]:
        q = c.add_paragraph(); q.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY; _texto(q, l)
        for rr in q.runs:
            rr.font.size = Pt(9)
    q = c.add_paragraph(); r = q.add_run(NOTA[idi]); r.italic = True; r.font.size = Pt(7); r.font.color.rgb = GRIS
    _par(doc, "", despues=4)

    # ---- cuerpo a dos columnas / two-column body
    _seccion(doc, 2)
    puestas_f, puestas_t, en_refs, primero = set(), set(), False, True
    for l in lineas[i1:]:
        if l.startswith("## "):
            nombre = l[3:]
            en_refs = nombre.startswith(("Referencias", "References"))
            if en_refs:                                                   # conflicto de interés antes de las referencias
                _par(doc, conflicto, tam=8, alin=WD_ALIGN_PARAGRAPH.JUSTIFY, antes=4, despues=4)
            p = _par(doc, nombre.upper(), tam=9, negrita=True, color=AZUL, antes=8, despues=3)
            p.paragraph_format.keep_with_next = True
            primero = True
            pequeño = nombre.startswith(("Datos y recursos", "Data and Resources", "Agradecimientos", "Acknowledgments",
                                         "Material suplementario", "Supplemental"))
            continue
        if l.startswith("### "):
            p = _par(doc, f"*{l[4:]}*", tam=9.5, negrita=True, antes=4, despues=1); p.paragraph_format.keep_with_next = True
            primero = True
            continue
        if en_refs:
            if l.startswith("*"):
                continue
            p = _par(doc, l, tam=7.5, alin=WD_ALIGN_PARAGRAPH.JUSTIFY, despues=1)
            p.paragraph_format.left_indent = Inches(0.15); p.paragraph_format.first_line_indent = Inches(-0.15)
            continue
        tam = 8 if pequeño else 9.5
        if _ec.es_ecuacion(l):                                            # ecuación editable / editable equation
            _ec.agregar(doc, l, ancho_in=(ANCHO - 0.25) / 2, tam_pt=9.5)
            primero = True
            continue
        if l.startswith("- "):
            p = _par(doc, "• " + l[2:], tam=tam, alin=WD_ALIGN_PARAGRAPH.JUSTIFY, despues=1)
            p.paragraph_format.left_indent = Inches(0.12); p.paragraph_format.first_line_indent = Inches(-0.12)
        else:
            _par(doc, l.strip(), tam=tam, alin=WD_ALIGN_PARAGRAPH.JUSTIFY, sangria=0 if primero else 0.15, despues=0)
        primero = False
        for n in _menciones(l, pat_t):
            if n in tablas and n not in puestas_t:
                _tabla(doc, idi, *tablas[n]); puestas_t.add(n)
        for n in _menciones(l, pat_f):
            if 1 <= n <= len(pies_fig) and n not in puestas_f:
                _figura(doc, idi, raiz, n, pies_fig[n - 1], alts[n - 1]); puestas_f.add(n)
    for n in range(1, len(pies_fig) + 1):                                 # las que no se citaron / any not cited
        if n not in puestas_f:
            _figura(doc, idi, raiz, n, pies_fig[n - 1], alts[n - 1])
    for n in sorted(set(tablas) - puestas_t):
        _tabla(doc, idi, *tablas[n])
    _anexos(doc, idi, raiz, pies_fig)
    salida.mkdir(parents=True, exist_ok=True)
    out = salida / f"SRL_maqueta_2col_{idi}.docx"
    doc.save(out)
    return out


def _anexos(doc, idi, raiz, pies_fig):
    """Al final de la maqueta: lista de pies de figura (texto principal) y material suplementario (Figs. S1–S10 y títulos
    de las Tablas S1–S9). / At the end: list of figure captions and the supplemental material."""
    es = idi == "es"
    _seccion(doc, 1)
    p = _par(doc, "PIES DE FIGURA" if es else "FIGURE CAPTIONS", tam=9, negrita=True, color=AZUL, antes=8, despues=4)
    p.paragraph_format.page_break_before = True
    for pf in pies_fig:
        _par(doc, pf, tam=8.5, alin=WD_ALIGN_PARAGRAPH.JUSTIFY, despues=4)
    p = _par(doc, "MATERIAL SUPLEMENTARIO" if es else "SUPPLEMENTAL MATERIAL", tam=11, negrita=True, color=AZUL, antes=0, despues=6)
    p.paragraph_format.page_break_before = True
    S = f"{raiz}/06_articulo/suplementario"
    et = "Figura" if es else "Figure"
    for i, (nom, pf) in enumerate(zip(FIGS_S, PIES_S[idi]), 1):
        im = Image.open(f"{S}/{nom}_{idi}.png").convert("RGB")
        if im.width > 2400:
            im = im.resize((2400, round(im.height * 2400 / im.width)), Image.LANCZOS)
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=88, dpi=(300, 300)); buf.seek(0)
        ancho = min(ANCHO, 7.6 * im.width / im.height)
        q = doc.add_paragraph(); q.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if i > 1:
            q.paragraph_format.page_break_before = True
        q.paragraph_format.keep_with_next = True
        q.add_run().add_picture(buf, width=Inches(ancho))
        _par(doc, f"**{et} S{i}.** {pf}", tam=8.5, alin=WD_ALIGN_PARAGRAPH.JUSTIFY, despues=6)
    p = _par(doc, "Tablas del material suplementario" if es else "Supplemental tables", tam=9, negrita=True, color=AZUL,
             antes=10, despues=4)
    p.paragraph_format.page_break_before = True
    et = "Tabla" if es else "Table"
    for i, t in enumerate(TIT_S[idi], 1):
        _par(doc, f"**{et} S{i}.** {t}", tam=8.5, alin=WD_ALIGN_PARAGRAPH.JUSTIFY, despues=4)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", default=r"D:\Mi unidad\InSAR_LaGuaira_Resultados\GUAIRA-SAR")
    a = ap.parse_args()
    for idi in ("es", "en"):
        o = hacer(idi, a.raiz, Path(a.raiz) / "06_articulo" / "manuscrito" / "maqueta")
        print(f"✅ {o}  ({o.stat().st_size / 1e6:.1f} MB)")
