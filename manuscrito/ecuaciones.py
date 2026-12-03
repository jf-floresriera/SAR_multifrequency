# -*- coding: utf-8 -*-
"""
ECUACIONES EDITABLES DE WORD (OMML) / EDITABLE WORD EQUATIONS (OMML)
====================================================================
SRL pide ecuaciones editables (no imágenes), numeradas a la derecha entre paréntesis y puntuadas como oraciones.
En el Markdown del manuscrito cada ecuación va en una línea propia, con su LaTeX solo como referencia legible:

    $$\\Delta\\mathrm{COH} = \\mathrm{coh}_{\\mathrm{pre}} - \\mathrm{coh}_{\\mathrm{co}},$$ (1)

hacer_word.py y hacer_maqueta.py reconocen esas líneas y escriben la ecuación nativa de Word (Office Math), centrada y con su
número a la derecha. El contenido de cada ecuación está definido aquí (no se interpreta el LaTeX), así no hace falta pandoc
ni ninguna librería extra, y funciona igual en Colab, en Windows y en VS Code.

SRL requires editable equations (not images), numbered on the right in parentheses and punctuated as sentences. In the
manuscript Markdown each equation sits on its own line (LaTeX only as a readable reference); the Word builders detect those
lines and write a native Word equation, centered, with its number on the right. Equation content is defined here (the LaTeX
is not parsed), so no pandoc or extra library is needed.
"""
import re

from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml import parse_xml
from docx.shared import Inches

M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
PATRON = re.compile(r"^\$\$(.+)\$\$\s*\((\d+)\)\s*$")


def _x(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def r(t, recta=False):
    """Texto matemático; recta=True para nombres (COH, AUC, LOS) y números / upright for names and numbers."""
    sty = '<m:rPr><m:sty m:val="p"/></m:rPr>' if recta else ""
    return (f'<m:r>{sty}<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/></w:rPr>'
            f'<m:t xml:space="preserve">{_x(t)}</m:t></m:r>')


def frac(num, den):
    return f"<m:f><m:num>{num}</m:num><m:den>{den}</m:den></m:f>"


def sub(base, s):
    return f"<m:sSub><m:e>{base}</m:e><m:sub>{s}</m:sub></m:sSub>"


def sup(base, s):
    return f"<m:sSup><m:e>{base}</m:e><m:sup>{s}</m:sup></m:sSup>"


def raiz(e):
    return f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e>{e}</m:e></m:rad>'


def par(e, a="(", b=")"):
    return f'<m:d><m:dPr><m:begChr m:val="{a}"/><m:endChr m:val="{b}"/></m:dPr><m:e>{e}</m:e></m:d>'


def _derivada(var):
    return frac(r("∂") + r("LOS", True), r("∂") + r(var))


# Contenido de cada ecuación por número / content of each equation by number
ECUACIONES = {
    1: (r("Δ", True) + r("COH", True) + r(" = ", True) + sub(r("coh", True), r("pre", True)) + r(" − ", True)
        + sub(r("coh", True), r("co", True)) + r(",", True)),
    2: r("AUC", True) + r(" = ", True) + frac(r("δ") + r(" + ", True) + r("1", True), r("2", True)) + r(".", True),
    3: (par(r("∇", True) + r("LOS", True), "|", "|") + r(" = ", True)
        + raiz(sup(par(_derivada("x")), r("2", True)) + r(" + ", True) + sup(par(_derivada("y")), r("2", True))) + r(",", True)),
}


def es_ecuacion(linea):
    """Devuelve el número si la línea es una ecuación en bloque ($$…$$ (n)); si no, None."""
    m = PATRON.match(linea.strip())
    return int(m.group(2)) if m else None


def agregar(doc, linea, ancho_in=6.5, tam_pt=None):
    """Añade un párrafo con la ecuación centrada y su número a la derecha. ancho_in = ancho útil del texto (pulgadas)."""
    m = PATRON.match(linea.strip())
    n = int(m.group(2))
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.tab_stops.add_tab_stop(Inches(ancho_in / 2), WD_TAB_ALIGNMENT.CENTER)
    pf.tab_stops.add_tab_stop(Inches(ancho_in), WD_TAB_ALIGNMENT.RIGHT)
    pf.first_line_indent = Inches(0)
    p.add_run("\t")
    if n in ECUACIONES:
        p._p.append(parse_xml(f'<m:oMath xmlns:m="{M}" xmlns:w="{W}">{ECUACIONES[n]}</m:oMath>'))
    else:                                                    # sin definición: texto plano / no definition: plain text
        p.add_run(m.group(1))
    run = p.add_run(f"\t({n})")
    if tam_pt:
        from docx.shared import Pt
        for rr in p.runs:
            rr.font.size = Pt(tam_pt)
    return p
