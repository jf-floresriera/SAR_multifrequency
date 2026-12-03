# -*- coding: utf-8 -*-
"""
MANUSCRITO EN WORD CON EL FORMATO DE SRL (español e inglés) / SRL-formatted Word manuscript (Spanish and English)
================================================================================================================
Lee manuscrito_SRL_{es,en}.md, las tablas y las figuras definitivas de <RAIZ>/06_articulo (src/paquete_articulo.py) y escribe
<RAIZ>/06_articulo/manuscrito/SRL_manuscrito_{es,en}.docx con el formato de envío de Seismological Research Letters
y, aparte (SRL publica el suplemento como archivo propio), SRL_suplemento_es.docx / SRL_supplement_en.docx con las Figs. S1–S10 y
Tablas S1–S9, y la carta al editor (SRL_carta_editor_es.docx / SRL_cover_letter_en.docx). Formato del manuscrito:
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

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ecuaciones as _ec                      # ecuaciones editables (OMML) / editable equations

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass
AQUI = Path(__file__).resolve().parent
Image.MAX_IMAGE_PIXELS = None

FIGS = ["Fig01_ubicacion", "Fig02_datos_cobertura", "Fig03_flujo_trabajo", "Fig04_LOS_C_vs_L", "Fig05_este_vertical", "Fig06_perfil",
        "Fig07_coherencia_cobertura", "Fig08_perdida_coherencia", "Fig09_banda_X_compuesta", "Fig10_danio_deformacion"]
TXT = {
    "es": dict(tablas="Tablas", figuras="Figuras", tabla="Tabla", figura="Figura", pies="## Pies de figura", refs="## Referencias",
               t1="Pares interferométricos cosísmicos utilizados. Las imágenes Umbra (banda X) y Vantor (ópticas) se describen en el texto.",
               t2="Procesamiento y referencia de cada producto interferométrico. Desfase: valor restado para referir al campo lejano "
                  "(mediana de los píxeles a más de 20 km de las fallas activas); «sin ref.»: producto sin píxeles suficientes (< 500) "
                  "en el campo lejano, que no se refirió. Coherencia: porcentaje de los píxeles de tierra dentro de la huella del "
                  "producto con coherencia ≥ 0,3 (no disponible para los productos de UCSD).",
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
                  "(median of pixels more than 20 km from active faults); not ref.: product with too few (< 500) far-field pixels, "
                  "which was not referenced. Coherence: percentage of land pixels within the product footprint with coherence ≥ 0.3 "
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
        if re.fullmatch(r"\*\*[^*]+\*\*", trozo):
            r = par.add_run(trozo[2:-2]); r.bold = True
        elif re.fullmatch(r"\*[^*]+\*", trozo):                     # solo si cierra: «* Autor…» no es cursiva (perdía la última letra del correo)
            r = par.add_run(trozo[1:-1]); r.italic = not cursiva_base
        else:
            r = par.add_run(trozo); r.italic = cursiva_base
    return par


def _pies_y_alt(pies):
    """Pies de figura y su texto alternativo (línea «Alt-text:» / «Texto alternativo:» tras cada pie)."""
    cap, alt = [], []
    for l in pies.strip().splitlines():
        l = l.strip()
        if l.startswith("**"):
            cap.append(l); alt.append("")
        elif l.startswith(("Alt-text:", "Texto alternativo:")) and cap:
            alt[-1] = l
    return cap, alt


def _alt_imagen(pic, alt):
    """Guarda el texto alternativo también en la imagen (accesibilidad de Word) / alt-text stored in the picture too."""
    if alt:
        pic._inline.docPr.set("descr", alt.split(":", 1)[1].strip())


import json as _json
_CONTACTO = AQUI / "contacto_local.json"          # NO va a GitHub (.gitignore): correo del autor de correspondencia
CORREO = None


def _leer_correo(raiz=None):
    """Correo desde manuscrito/contacto_local.json (PC) o <raiz>/05_documentacion/contacto_local.json (Drive, para Colab)."""
    global CORREO
    for f in (_CONTACTO, Path(raiz) / "05_documentacion" / "contacto_local.json" if raiz else None):
        if f is not None and f.exists():
            CORREO = _json.loads(f.read_text(encoding="utf-8")).get("correo")
            return CORREO
    return CORREO


_leer_correo()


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


def _tablas_datos(idi, raiz):
    """Filas de las Tablas 1–3 / rows of Tables 1–3: [(num, título, cabecera, filas, anchos)]."""
    TX = TXT[idi]
    T = f"{raiz}/06_articulo/tablas"
    t1 = pd.read_csv(f"{T}/Tabla1_datos_es.csv")
    filas = [[r.sensor, r.banda, r["dirección"], r.track + ("" if "UCSD" in r.sensor else " " + r.producto.split("_")[2] if r.producto.startswith("NISAR") else ""),
              r.fecha_ref, r.fecha_sec, r.linea_base_dias, r["días tras el sismo"],
              TX["propio"] if r["fuente de datos"] == "propio" else TX["ucsd"]] for _, r in t1.iterrows()]
    out = [(1, TX["t1"], TX["c1"], filas, [1.0, 0.45, 0.65, 0.8, 0.85, 0.85, 0.5, 0.7, 0.7])]
    t2 = pd.read_csv(f"{T}/Tabla2_procesamiento_es.csv")
    filas = [[r.sensor, r.track + (" " + r.producto.split("_")[2] if r.producto.startswith("NISAR") else ""),
              r.ionosfera if idi == "es" else IONO_EN.get(r.ionosfera, r.ionosfera),
              (("sin ref." if idi == "es" else "not ref.") if pd.isna(r.offset_referencia_mm)
               else f"{r.offset_referencia_mm:.1f}".replace(".", "," if idi == "es" else ".")),
              "—" if pd.isna(r.coh_ge_umbral_pct) else f"{r.coh_ge_umbral_pct:.1f}".replace(".", "," if idi == "es" else ".")]
             for _, r in t2.iterrows()]
    out.append((2, TX["t2"], TX["c2"], filas, [1.1, 0.9, 2.6, 0.9, 1.0]))
    t3 = pd.read_csv(f"{T}/Tabla3_deteccion_danio_{idi}.csv")
    c = t3.columns
    dec = (lambda v: f"{v:+.2f}".replace(".", ",")) if idi == "es" else (lambda v: f"{v:+.2f}")
    filas = [[r[c[0]], r[c[1]], r[c[2]], f"{r[c[3]]} / {r[c[4]]} / {r[c[5]]}", dec(r[c[6]]),
              r[c[7]].replace(".", ",").replace(", ", "; ") if idi == "es" else r[c[7]],
              f"{r[c[8]]:.2f}".replace(".", "," if idi == "es" else "."), dec(r[c[10]]),
              "< 0,001" if (idi == "es" and r[c[11]] < 1e-3) else "< 0.001" if r[c[11]] < 1e-3
              else f"{r[c[11]]:.3f}".replace(".", "," if idi == "es" else ".")] for _, r in t3.iterrows()]
    out.append((3, TX["t3"], TX["c3"], filas, [0.45, 1.3, 1.2, 1.0, 0.65, 0.85, 0.45, 0.6, 0.55]))
    return out


# ---------------------------------------------------------------- documento / document
def hacer(idi, raiz, salida):
    global TX
    TX = TXT[idi]
    md = (AQUI / f"manuscrito_SRL_{idi}.md").read_text(encoding="utf-8")
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    cuerpo, pies = md.split(TX["pies"])
    pies_fig, alts = _pies_y_alt(pies)
    md = cuerpo.replace("[correo]", CORREO or "[correo]").replace("[e-mail]", CORREO or "[e-mail]")
    cuerpo = md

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
    tras_ecuacion = False
    for linea in cuerpo.splitlines():
        l = linea.rstrip()
        if not l.strip():
            continue
        if _ec.es_ecuacion(l):                                             # ecuación editable de Word / editable Word equation
            _ec.agregar(doc, l, ancho_in=6.5); tras_ecuacion = True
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
        elif l.startswith(("**Authors:**", "**Autores:**", "**Author:**", "**Autor:**")):           # «*» = autor de correspondencia, no cursiva
            p = doc.add_paragraph(); r = p.add_run(l.split("**")[1]); r.bold = True; p.add_run(l.split("**", 2)[2])
        elif l.startswith("- "):
            p = doc.add_paragraph(style="List Bullet"); _texto(p, l[2:])
        elif en_refs and l.startswith("*") and l.endswith("*") and not l.startswith("**"):
            p = doc.add_paragraph(); _texto(p, l, cursiva_base=False)     # nota sobre el estilo de referencias
        else:
            p = doc.add_paragraph(); _texto(p, l.strip())
            if en_refs:                                                  # sangría francesa / hanging indent
                p.paragraph_format.left_indent = Inches(0.5); p.paragraph_format.first_line_indent = Inches(-0.5)
            elif not l.startswith("**") and not tras_ecuacion:
                p.paragraph_format.first_line_indent = Inches(0.5)
        tras_ecuacion = False

    # ---- tablas / tables
    _salto(doc)
    for num, tit, cab, filas, anchos in _tablas_datos(idi, raiz):
        _tabla(doc, num, tit, cab, filas, 8, anchos)

    # ---- pies y figuras / captions and figures
    p = _par(doc); r = p.add_run(TX["pies"][3:]); r.bold = True
    for pf, al in zip(pies_fig, alts):
        _texto(doc.add_paragraph(), pf)
        if al:
            doc.add_paragraph(al)                                        # SSA: alt-text en línea aparte tras el pie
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
        pic = p.add_run().add_picture(buf, width=Inches(min(6.5, ancho)))
        _alt_imagen(pic, alts[i - 1])
        q = doc.add_paragraph(); q.paragraph_format.line_spacing = 1.0; _texto(q, pf)
        if alts[i - 1]:
            q = doc.add_paragraph(alts[i - 1]); q.paragraph_format.line_spacing = 1.0
    salida.mkdir(parents=True, exist_ok=True)
    out = salida / f"SRL_manuscrito_{idi}.docx"
    doc.save(out)
    return out


# ================================================================ MATERIAL SUPLEMENTARIO / SUPPLEMENTAL MATERIAL
# SRL publica el suplemento como archivo aparte (no dentro del manuscrito); el manuscrito solo lo describe.
# SRL publishes the supplement as a separate file; the manuscript only describes it.
FIGS_S = ["FigS1_UCSD_LOS_region", "FigS2_UCSD_LOS_costa", "FigS3_franjas_con_UCSD", "FigS4_LOS_con_UCSD", "FigS5_perfil_con_UCSD",
          "FigS6_mosaico_NISAR", "FigS7_cronologia_adquisiciones", "FigS8_ventanas_X_crudo", "FigS9_ventanas_X_clases",
          "FigS10_indices_X_completos"]
PIES_S = {
    "es": [
        "Desplazamiento en la línea de vista (mm; positivo hacia el satélite) de los siete productos procesados por Scripps "
        "Institution of Oceanography/UC San Diego (UCSD): ALOS-2 040A, 134D y 135D, y NISAR 054D, 061A, 126D y 162A, en la región, con "
        "las fallas activas de la base GEM (líneas discontinuas), el epicentro del Mw 7,5 (estrella) y los sitios de daño. Los productos "
        "ALOS-2 no tienen corrección ionosférica. Productos no revisados por pares.",
        "Igual que la Figura S1, en la costa de La Guaira.",
        "Franjas interferométricas (fase re-envuelta; un ciclo = λ/2: 27,7 mm en banda C y 119 mm en banda L) de Sentinel-1 (a, b) y NISAR "
        "(c, d) procesados en este trabajo y de ALOS-2 procesado por UCSD (e, f), en geometrías ascendente y descendente.",
        "Desplazamiento en la línea de vista (±400 mm; positivo hacia el satélite) de los mismos productos de la Figura S3, con contornos "
        "cada 100 mm.",
        "Mediana del desplazamiento en la línea de vista a lo largo del perfil norte–sur de la Figura 6: (a) mosaicos de Sentinel-1 y NISAR "
        "procesados en este trabajo; (b) mosaicos de ALOS-2 y NISAR procesados por UCSD.",
        "Mosaicos del desplazamiento en la línea de vista (izquierda) y producto que aporta cada píxel (derecha): ALOS-2 descendente (UCSD), "
        "NISAR ascendente y descendente (este trabajo) y NISAR ascendente y descendente (UCSD). El mosaico NISAR ascendente se calculó tras "
        "recortar 10 km del borde este de la pasada 162A (frame 7), donde la fase estaba mal desenvuelta.",
        "Cronología de las adquisiciones de cada sensor alrededor del sismo (línea vertical discontinua: 24 de junio de 2026), con los pares "
        "interferométricos usados (líneas continuas) y los pares externos de UCSD (líneas discontinuas).",
        "Las cinco ventanas de banda X: S1–S4 (700 × 700 m) y S5, aeropuerto de Maiquetía (1100 × 1100 m). Columnas: imagen óptica Vantor "
        "antes (21 de marzo de 2026) y después del sismo (29 de junio de 2026), y escenas Umbra de 48° (30 de junio) y 27° (2 de julio) "
        "co-registradas con el desfase medido en cada ventana. Imágenes ópticas © 2026 Vantor, Open Data Program, CC BY-NC 4.0; Umbra Open Data, CC BY 4.0.",
        "Igual que la Figura S8, con el contorno de cada edificio coloreado por clase de daño (HOTOSM y Copernicus EMS).",
        "Los cuatro índices de banda X con mayor |δ| de Cliff entre edificios destruidos y sin daño en cada escena Umbra (48°, fila superior; "
        "27°, fila inferior), con el δ sin co-registro entre paréntesis, el tamaño del efecto ε² y el valor p corregido por Holm.",
    ],
    "en": [
        "Line-of-sight displacement (mm; positive toward the satellite) of the seven products processed by Scripps Institution of "
        "Oceanography/UC San Diego (UCSD): ALOS-2 040A, 134D, and 135D, and NISAR 054D, 061A, 126D, and 162A, over the region, with the "
        "active faults of the GEM database (dashed lines), the Mw 7.5 epicenter (star), and the damage sites. The ALOS-2 products have no "
        "ionospheric correction. Products not peer reviewed.",
        "Same as Figure S1, along the La Guaira coast.",
        "Interferometric fringes (rewrapped phase; one cycle = λ/2: 27.7 mm in C-band and 119 mm in L-band) of Sentinel-1 (a, b) and NISAR "
        "(c, d) processed in this study and of ALOS-2 processed by UCSD (e, f), in ascending and descending geometries.",
        "Line-of-sight displacement (±400 mm; positive toward the satellite) of the same products as in Figure S3, with contours every 100 mm.",
        "Median line-of-sight displacement along the north–south profile of Figure 6: (a) Sentinel-1 and NISAR mosaics processed in this "
        "study; (b) ALOS-2 and NISAR mosaics processed by UCSD.",
        "Line-of-sight displacement mosaics (left) and the product contributing each pixel (right): descending ALOS-2 (UCSD), ascending and "
        "descending NISAR (this study), and ascending and descending NISAR (UCSD). The ascending NISAR mosaic was computed after trimming "
        "10 km from the eastern edge of track 162A (frame 7), where the phase was incorrectly unwrapped.",
        "Timeline of the acquisitions of each sensor around the earthquake (vertical dashed line: 24 June 2026), with the interferometric "
        "pairs used (solid lines) and the external UCSD pairs (dashed lines).",
        "The five X-band windows: S1–S4 (700 × 700 m) and S5, Maiquetía airport (1100 × 1100 m). Columns: Vantor optical image before "
        "(21 March 2026) and after the earthquake (29 June 2026), and Umbra scenes at 48° (30 June) and 27° (2 July) co-registered with the "
        "offset measured in each window. Optical imagery © 2026 Vantor, Open Data Program, CC BY-NC 4.0; Umbra Open Data, CC BY 4.0.",
        "Same as Figure S8, with the outline of each building colored by damage class (HOTOSM and Copernicus EMS).",
        "The four X-band indices with the largest Cliff's |δ| between destroyed and undamaged buildings in each Umbra scene (48°, top row; "
        "27°, bottom row), with δ without co-registration in parentheses, the ε² effect size, and the Holm-corrected p-value.",
    ],
}
TABLAS_S = ["TablaS1_calidad", "TablaS2_mosaicos", "TablaS3_comparaciones", "TablaS4_dcoh_por_pasada", "TablaS5_indices_X_completos",
            "TablaS6_coregistro_X", "TablaS7_sensibilidad_X", "TablaS8_danio_por_distancia", "TablaS9_regresion_logistica"]
TIT_S = {
    "es": ["Calidad de cada producto interferométrico: cobertura, coherencia en tierra y mar, amplitud de las franjas, relación señal/ruido, "
           "ruido en el campo lejano y diagnóstico.",
           "Productos que forman cada mosaico, desfase aplicado y diferencia en la zona de solape (RMS y MAD).",
           "Comparación entre bandas (componentes Este y Vertical, L − C, en los píxeles de tierra comunes) y entre nuestros productos NISAR y "
           "los de UCSD (sesgo, RMSE, MAD, R² y porcentaje dentro de ±20 mm).",
           "Pérdida de coherencia (ΔCOH) por pasada y clase de daño: medianas, Kruskal–Wallis, δ de Cliff (IC 95 %) y AUC.",
           "Los nueve índices de banda X por escena Umbra, con y sin co-registro: medianas por clase, Kruskal–Wallis, ε², δ de Cliff (IC 95 %), "
           "AUC y p corregido por Holm.",
           "Desfase aplicado (ΔE, ΔN) y calidad del co-registro por ventana y escena: correlación de bordes (NCC) e información mutua "
           "normalizada (NMI) sin mover y alineado, residuo por cuadrantes y RMSE del registro.",
           "Sensibilidad al co-registro: δ de Cliff (destruido frente a sin daño) de cada índice X alineado y sin alinear, y cambio de |δ|.",
           "Distancia a la falla y gradientes LOS (bandas C y L) por clase de daño: medianas, Kruskal–Wallis y δ de Cliff (IC 95 %).",
           "Regresiones logísticas del daño y de los edificios destruidos: AUC por validación cruzada espacial (bloques de 2 km), media y "
           "desviación entre pliegues, razón de momios por desviación estándar y pseudo-R²."],
    "en": ["Quality of each interferometric product: coverage, coherence over land and sea, fringe amplitude, signal-to-noise ratio, "
           "far-field noise, and diagnosis.",
           "Products forming each mosaic, applied offset, and difference in the overlap (RMS and MAD).",
           "Comparison between bands (East and Up components, L − C, on common land pixels) and between our NISAR products and those of UCSD "
           "(bias, RMSE, MAD, R², and percentage within ±20 mm).",
           "Coherence loss (ΔCOH) per track and damage class: medians, Kruskal–Wallis, Cliff's δ (95% CI), and AUC.",
           "The nine X-band indices per Umbra scene, with and without co-registration: medians per class, Kruskal–Wallis, ε², Cliff's δ "
           "(95% CI), AUC, and Holm-corrected p.",
           "Applied offset (ΔE, ΔN) and co-registration quality per window and scene: edge correlation (NCC) and normalized mutual "
           "information (NMI) unshifted and aligned, residual per quadrant, and registration RMSE.",
           "Sensitivity to co-registration: Cliff's δ (destroyed versus undamaged) of each X index aligned and unaligned, and change in |δ|.",
           "Fault distance and LOS gradients (C- and L-band) by damage class: medians, Kruskal–Wallis, and Cliff's δ (95% CI).",
           "Logistic regressions of damage and of destroyed buildings: AUC from spatial cross-validation (2 km blocks), mean and standard "
           "deviation across folds, odds ratio per standard deviation, and pseudo-R²."],
}
# Encabezados que quedaron en español en las tablas «_en» / headers left in Spanish in the «_en» tables
COL_EN = {"cobertura_coh0.1_pct": "coverage_coh0.1_pct", "cobertura_coh0.2_pct": "coverage_coh0.2_pct", "cobertura_coh0.3_pct": "coverage_coh0.3_pct",
          "cobertura_coh0.4_pct": "coverage_coh0.4_pct", "id_en_mosaico": "id_in_mosaic", "familia": "family", "direccion": "direction",
          "mirada_E_media": "mean_look_E", "mirada_U_media": "mean_look_U", "metodo_desfase": "offset_method", "pix_tierra": "land_pixels",
          "cobertura_C_tierra_pct": "C_land_coverage_pct", "cobertura_L_tierra_pct": "L_land_coverage_pct", "comun_tierra_pct": "common_land_pct",
          "n_comun": "n_common", "par": "pair", "n_celdas": "n_cells", "sesgo_UCSD_menos_propio_cm": "bias_UCSD_minus_own_cm",
          "dentro_20mm_pct": "within_20mm_pct", "indice": "index", "alineado": "aligned", "sin_alinear": "unaligned", "cambio": "change_abs_delta"}
VAL_EN = {"Este": "East", "Vertical": "Up", "alineado": "aligned", "sin_alinear": "unaligned", "arrastre-local": "manual drag (PC)",
          "CV local": "local CV", "fracción de sombra": "shadow fraction", "fracción brillante": "bright fraction", "σ medio (dB)": "mean σ (dB)",
          "GLCM entropía": "GLCM entropy", "GLCM contraste": "GLCM contrast", "GLCM homogeneidad": "GLCM homogeneity",
          "GLCM disimilitud": "GLCM dissimilarity", "umbra1": "Umbra 48° left", "umbra2": "Umbra 27° right"}
VAL_EN.update({"campo lejano": "far field", "solape": "overlap", "L − C (Este/Vertical, tierra, píxeles comunes)": "L − C (East/Up, land, common pixels)",
               "NISAR propio vs UCSD (LOS)": "own NISAR vs UCSD (LOS)", "vecinas-S2-S4-AERO+auto-local": "from neighbors S2–S4 and airport + local automatic"})
VAL_ES = {"umbra1": "Umbra 48° izq.", "umbra2": "Umbra 27° der."}
DIAG_EN = [  # diagnóstico automático de la Tabla S1 / automatic diagnosis in Table S1
    (r"(\d+) % de la huella es MAR \(incoherente\): la cobertura global subestima la de tierra \((\d+) % de la tierra supera coh ≥ 0.3\)",
     r"\1% of the footprint is SEA (incoherent): overall coverage underestimates land coverage (\2% of land has coh ≥ 0.3)"),
    (r"solo (\d+) % de los píxeles supera coh ≥ 0.3", r"only \1% of pixels have coh ≥ 0.3"),
    (r"OK: la señal se distingue del ruido", "OK: signal distinguishable from noise"),
    (r"menos de 1 franja entre p2 y p98: para un Mw 7,5 se esperan decenas cerca de la falla",
     "less than 1 fringe between p2 and p98: tens are expected near the fault for an Mw 7.5"),
]


def _diag_en(v):
    if isinstance(v, str):
        for a, b in DIAG_EN:
            v = re.sub(a, b, v)
    return v


def _fmt(v, idi):
    if isinstance(v, float):
        if pd.isna(v):
            return "—"
        t = f"{v:.0f}" if abs(v) >= 1000 else f"{v:.3g}" if abs(v) < 0.01 and v != 0 else f"{v:.3f}".rstrip("0").rstrip(".")
        return t.replace(".", ",") if idi == "es" else t
    return str(v)


def _csv_s(T, nombre, idi):
    for f in (f"{T}/{nombre}_{idi}.csv", f"{T}/{nombre}.csv"):
        if Path(f).exists():
            d = pd.read_csv(f)
            if idi == "en":
                d = d.rename(columns=COL_EN)
                d = d.apply(lambda c: c.map(lambda v: _diag_en(VAL_EN.get(v, v))) if c.dtype == object else c)
            else:
                d = d.apply(lambda c: c.map(lambda v: VAL_ES.get(v, v)) if c.dtype == object else c)
            return d
    raise FileNotFoundError(nombre)


def hacer_suplemento(idi, raiz, salida):
    global TX
    TX = TXT[idi]
    md = (AQUI / f"manuscrito_SRL_{idi}.md").read_text(encoding="utf-8")
    titulo = next(l[2:] for l in md.splitlines() if l.startswith("# "))
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, m, Inches(1))
    st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    st.paragraph_format.line_spacing = 1.15; st.paragraph_format.space_after = Pt(6)
    pie = sec.footer.paragraphs[0]; pie.alignment = WD_ALIGN_PARAGRAPH.CENTER; _campo(pie, "PAGE")

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Material suplementario" if idi == "es" else "Supplemental Material"); r.bold = True; r.font.size = Pt(14)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = p.add_run(titulo); r.italic = True
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run("Jesús Enrique Flores-Riera, Ivan Lizarazo · Seismological Research Letters")
    intro = ("Este suplemento contiene diez figuras y nueve tablas que amplían los métodos y resultados del artículo: los productos "
             "de UCSD usados como referencia externa en banda L (Figs. S1–S5), los mosaicos NISAR tras el recorte del borde de pasada "
             "(Fig. S6), la cronología de adquisiciones (Fig. S7), las cinco ventanas de banda X (Figs. S8 y S9) y todos los índices de "
             "banda X (Fig. S10), y las tablas de calidad, comparación y estadística (Tablas S1–S9). Las tablas también se entregan como "
             "archivos CSV. El código y el cuaderno que generan todo el material están en https://github.com/jf-floresriera/SAR_multifrequency."
             if idi == "es" else
             "This supplement contains ten figures and nine tables that expand the methods and results of the article: the UCSD products "
             "used as an external L-band reference (Figs. S1–S5), the NISAR mosaics after trimming the track edge (Fig. S6), the acquisition "
             "timeline (Fig. S7), the five X-band windows (Figs. S8 and S9) and all X-band indices (Fig. S10), and the quality, comparison, "
             "and statistics tables (Tables S1–S9). The tables are also provided as CSV files. The code and notebook that produce all this "
             "material are at https://github.com/jf-floresriera/SAR_multifrequency.")
    doc.add_paragraph(intro)

    S = f"{raiz}/06_articulo/suplementario"
    etiqueta_f = "Figura" if idi == "es" else "Figure"
    for i, (nom, pf) in enumerate(zip(FIGS_S, PIES_S[idi]), 1):
        im = Image.open(f"{S}/{nom}_{idi}.png").convert("RGB")
        if im.width > 2400:
            im = im.resize((2400, round(im.height * 2400 / im.width)), Image.LANCZOS)
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=92, dpi=(300, 300)); buf.seek(0)
        ancho = min(6.5, 6.6 * im.width / im.height)                     # alto ≤ 6,6 in: el pie cabe en la página / caption fits
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.page_break_before = True
        p.add_run().add_picture(buf, width=Inches(min(6.5, ancho)))
        _texto(doc.add_paragraph(), f"**{etiqueta_f} S{i}.** {pf}")

    # tablas en páginas horizontales / tables on landscape pages
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    sec2.orientation = 1                                                  # WD_ORIENT.LANDSCAPE
    sec2.page_width, sec2.page_height = Inches(11), Inches(8.5)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec2, m, Inches(0.6))
    etiqueta_t = "Tabla" if idi == "es" else "Table"
    for i, (nom, tit) in enumerate(zip(TABLAS_S, TIT_S[idi]), 1):
        d = _csv_s(S, nom, idi)
        p = doc.add_paragraph(); _texto(p, f"**{etiqueta_t} S{i}.** {tit}")
        if i > 1:
            p.paragraph_format.page_break_before = True
        tam = 6 if d.shape[1] > 14 else 7
        t = doc.add_table(rows=1, cols=d.shape[1]); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for c, h in zip(t.rows[0].cells, d.columns):
            c.text = ""; r = c.paragraphs[0].add_run(str(h).replace("_", " ")); r.bold = True; r.font.size = Pt(tam)
        for _, fila in d.iterrows():
            for c, v in zip(t.add_row().cells, fila):
                c.text = ""; r = c.paragraphs[0].add_run(_fmt(v, idi)); r.font.size = Pt(tam)
        for fila in t.rows:
            for c in fila.cells:
                pf = c.paragraphs[0].paragraph_format; pf.line_spacing = 1.0; pf.space_after = Pt(0)
    salida.mkdir(parents=True, exist_ok=True)
    out = salida / f"SRL_{'suplemento' if idi == 'es' else 'supplement'}_{idi}.docx"   # SSA: «supplement» en el nombre
    doc.save(out)
    return out


CARTA = {
"en": dict(nombre="SRL_cover_letter_en.docx", cuerpo=[
"Bogotá, {fecha}",
"To the Editor-in-Chief",
"Seismological Research Letters",
"Dear Editor,",
"We submit the manuscript \u201c{titulo}\u201d for consideration as a regular article in Seismological Research Letters.",
"The 24 June 2026 earthquake doublet (Mw 7.2 and 7.5) on the central coast of Venezuela was observed by synthetic aperture radar at three wavelengths and by sub-meter optical imagery, almost all openly released during the emergency. We use these data to compare, along one coastal strip, what each band shows from the fault to individual buildings. Sentinel-1 (C-band) and NISAR (L-band) agree almost line by line in a coastal profile; L-band keeps useful coherence in forest and separates collapsed buildings better than C-band; Umbra X-band images separate destroyed buildings best, but only after correcting a 100\u2013250 m offset that otherwise reverses the result; and the InSAR deformation field does not predict building damage within the coastal strip. We think these results are useful to the SRL readership for planning rapid damage assessment after future earthquakes.",
"The manuscript is original, has not been published, and is not under consideration elsewhere. Both authors approved the submission and declare no competing interests. All data are openly available from their providers, and the code and a reproducible notebook are at https://github.com/jf-floresriera/SAR_multifrequency (Zenodo DOI to be added before publication).",
"Figure 9 and Figures S8\u2013S9 of the electronic supplement contain Vantor Open Data imagery released under the Creative Commons Attribution-NonCommercial 4.0 license (CC BY-NC 4.0). We credit it as \u201c\u00a9 2026 Vantor\u201d and would appreciate the editorial office\u2019s guidance on whether this license is compatible with the publication option we select.",
"As described in Data and Resources, we used an AI assistant (Claude, Anthropic) to help write the processing code and to draft, translate and format parts of the text. We re-ran the full processing chain, checked every number in the text and tables against the code outputs, and revised the wording ourselves; we take full responsibility for the content.",
"Submission metadata: Flinn\u2013Engdahl region: Near coast of Venezuela (region 97); earthquake: 24 June 2026 Venezuela earthquake doublet (Mw 7.2 and Mw 7.5, USGS events us6000t7zc and us6000t7zp); suggested classification terms (to be matched to the journal\u2019s list): InSAR, remote sensing, earthquake damage, strike-slip faulting.",
"Sincerely,",
"Jes\u00fas Enrique Flores-Riera (corresponding author; ORCID 0000-0002-8167-4212) and Ivan Lizarazo (ORCID 0000-0002-9954-6921)",
"Departamento de Agronom\u00eda, Facultad de Ciencias Agrarias, Universidad Nacional de Colombia, Bogot\u00e1, Colombia \u00b7 {correo}",
]),
"es": dict(nombre="SRL_carta_editor_es.docx", cuerpo=[
"Bogot\u00e1, {fecha}",
"Al Editor en Jefe",
"Seismological Research Letters",
"Estimado Editor:",
"Sometemos el manuscrito \u00ab{titulo}\u00bb para su consideraci\u00f3n como art\u00edculo regular en Seismological Research Letters.",
"El doblete s\u00edsmico del 24 de junio de 2026 (Mw 7,2 y 7,5) en la costa central de Venezuela fue observado por radar de apertura sint\u00e9tica en tres longitudes de onda y por im\u00e1genes \u00f3pticas subm\u00e9tricas, casi todas liberadas en acceso abierto durante la emergencia. Con estos datos comparamos, en una misma franja costera, lo que muestra cada banda desde la falla hasta los edificios. Sentinel-1 (banda C) y NISAR (banda L) coinciden casi l\u00ednea por l\u00ednea en un perfil costero; la banda L conserva coherencia \u00fatil en el bosque y separa mejor el colapso que la banda C; las im\u00e1genes Umbra de banda X son las que mejor separan los edificios destruidos, pero solo tras corregir un desfase de 100\u2013250 m que, sin corregir, invierte el resultado; y la deformaci\u00f3n InSAR no predice el da\u00f1o por edificio dentro de la franja costera. Creemos que estos resultados son \u00fatiles para los lectores de SRL al planificar la evaluaci\u00f3n r\u00e1pida de da\u00f1o tras futuros sismos.",
"El manuscrito es original, no ha sido publicado y no est\u00e1 en consideraci\u00f3n en otra revista. Ambos autores aprueban el env\u00edo y declaran no tener conflictos de inter\u00e9s. Todos los datos est\u00e1n en acceso abierto en sus fuentes, y el c\u00f3digo y un cuaderno reproducible est\u00e1n en https://github.com/jf-floresriera/SAR_multifrequency (el DOI de Zenodo se agregar\u00e1 antes de la publicaci\u00f3n).",
"La Figura 9 y las Figuras S8\u2013S9 del suplemento contienen im\u00e1genes del Vantor Open Data Program liberadas bajo la licencia Creative Commons Atribuci\u00f3n-NoComercial 4.0 (CC BY-NC 4.0). Las acreditamos como \u00ab\u00a9 2026 Vantor\u00bb y agradecer\u00edamos la orientaci\u00f3n de la oficina editorial sobre si esta licencia es compatible con la modalidad de publicaci\u00f3n que elijamos.",
"Como se indica en Datos y recursos, usamos un asistente de inteligencia artificial (Claude, Anthropic) para ayudar a escribir el c\u00f3digo de procesamiento y para redactar, traducir y dar formato a partes del texto. Volvimos a ejecutar toda la cadena de procesamiento, verificamos cada cifra del texto y de las tablas contra las salidas del c\u00f3digo y revisamos la redacci\u00f3n nosotros mismos; asumimos plena responsabilidad por el contenido.",
"Datos para el env\u00edo: regi\u00f3n Flinn\u2013Engdahl: Near coast of Venezuela (regi\u00f3n 97); sismo: doblete de Venezuela del 24 de junio de 2026 (Mw 7,2 y Mw 7,5; eventos USGS us6000t7zc y us6000t7zp); t\u00e9rminos de clasificaci\u00f3n sugeridos (por ajustar a la lista de la revista): InSAR, teledetecci\u00f3n, da\u00f1o s\u00edsmico, fallas de rumbo.",
"Atentamente,",
"Jes\u00fas Enrique Flores-Riera (autor de correspondencia; ORCID 0000-0002-8167-4212) e Ivan Lizarazo (ORCID 0000-0002-9954-6921)",
"Departamento de Agronom\u00eda, Facultad de Ciencias Agrarias, Universidad Nacional de Colombia, Bogot\u00e1, Colombia \u00b7 {correo}",
]),
}


def hacer_carta(idi, salida, fecha):
    """Carta de presentaci\u00f3n al editor / cover letter to the editor."""
    md = (AQUI / f"manuscrito_SRL_{idi}.md").read_text(encoding="utf-8")
    titulo = next(l[2:].strip() for l in md.splitlines() if l.startswith("# "))
    doc = Document(); sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, m, Inches(1))
    st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(11)
    st.paragraph_format.line_spacing = 1.15; st.paragraph_format.space_after = Pt(8)
    for k, t in enumerate(CARTA[idi]["cuerpo"]):
        p = doc.add_paragraph(t.format(fecha=fecha, titulo=titulo, correo=CORREO or ("[correo]" if idi == "es" else "[e-mail]")))
        if k == 0:
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        elif len(t) > 200:
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    salida.mkdir(parents=True, exist_ok=True)
    out = salida / CARTA[idi]["nombre"]
    doc.save(out)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raiz", default=r"D:\Mi unidad\InSAR_LaGuaira_Resultados\GUAIRA-SAR")
    ap.add_argument("--salida", default=None, help="carpeta de salida (por defecto <raiz>/06_articulo/manuscrito)")
    ap.add_argument("--fecha", default=None, help="fecha de la carta AAAA-MM-DD (por defecto hoy) / cover-letter date")
    a = ap.parse_args()
    _leer_correo(a.raiz)
    import datetime as _dt
    _h = _dt.date.fromisoformat(a.fecha) if a.fecha else _dt.date.today()
    _MES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    a.fecha_carta = {"es": f"{_h.day} de {_MES[_h.month - 1]} de {_h.year}", "en": _h.strftime("%B ") + str(_h.day) + f", {_h.year}"}
    sal = Path(a.salida) if a.salida else Path(a.raiz) / "06_articulo" / "manuscrito"
    for idi in ("es", "en"):
        for f_ in (hacer, hacer_suplemento):
            o = f_(idi, a.raiz, sal)
            print(f"✅ {o}  ({o.stat().st_size / 1e6:.1f} MB)")
        o = hacer_carta(idi, sal, a.fecha_carta[idi])
        print(f"✅ {o}")
