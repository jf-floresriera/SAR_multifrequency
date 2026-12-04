# -*- coding: utf-8 -*-
"""
Maqueta v23 (ES y EN): GACOS adoptado / Layout v23 (ES and EN): GACOS adopted
==============================================================================
Parte de la maqueta v22 (editada por el autor) y:
  1) reemplaza las figuras que dependen del LOS (Figs. 4, 5, 6, 10 y S3–S6) por las del paquete 06_articulo;
  2) actualiza la Tabla 2 (desfases y columna de ionosfera/troposfera) y rehace las Tablas S1, S2, S3, S8 y S9;
  3) añade las Tablas S10 y S11 (sin corrección vs fase–altura vs GACOS);
  4) actualiza el texto (Métodos, Resultados, Discusión, Limitaciones, Datos y recursos, Suplemento y Texto S1).
Uso en Colab:  !python "{REPO}/manuscrito/actualizar_maqueta_v23.py" --raiz "{RAIZ}"
Busca SRL_maqueta_2col_{es,en}_v22.docx en {RAIZ}/07_articulo/{Español,English}/ y escribe *_v23.docx en la misma carpeta.
"""
import argparse
import copy
import io
import os
import re
import sys

import docx
import pandas as pd
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("--raiz", default="/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
ap.add_argument("--es", default=None, help="ruta de la maqueta v22 en español (si no, se busca en Drive)")
ap.add_argument("--en", default=None, help="ruta de la maqueta v22 en inglés")
A = ap.parse_args()
RAIZ = A.raiz
ART = f"{RAIZ}/06_articulo"
SUP, TAB, FIGD = f"{ART}/suplementario", f"{ART}/tablas", f"{ART}/figuras"


def buscar(nombre):
    """Busca la maqueta solo en carpetas conocidas del proyecto (recorrer todo Drive es lentísimo)."""
    carpetas = [f"{RAIZ}/07_articulo/Español", f"{RAIZ}/07_articulo/English", f"{RAIZ}/07_articulo",
                f"{ART}/manuscrito/maqueta", f"{ART}/manuscrito", ART]
    for base in carpetas:
        if os.path.exists(f"{base}/{nombre}"):
            return f"{base}/{nombre}"
    for base in (f"{RAIZ}/07_articulo", f"{ART}/manuscrito"):      # un nivel más, nunca todo Drive
        if os.path.isdir(base):
            for d in os.listdir(base):
                if os.path.exists(f"{base}/{d}/{nombre}"):
                    return f"{base}/{d}/{nombre}"
    return None


# ---------------------------------------------------------------- formato
def num(v, nd, idi):
    if v is None or (isinstance(v, float) and pd.isna(v)) or (isinstance(v, str) and not v.strip()):
        return "—"
    s = f"{float(v):.{nd}f}"
    return s.replace(".", ",") if idi == "es" else s


def entero(v, idi):
    if v is None or pd.isna(v):
        return "—"
    s = f"{int(round(float(v))):,}"
    return s.replace(",", " ") if idi == "es" else s


def ic(txt, idi):
    a, b = [float(x) for x in re.findall(r"-?\d+\.\d+", str(txt))]
    return f"[{num(a, 2, 'es')}; {num(b, 2, 'es')}]" if idi == "es" else f"[{a:.2f}, {b:.2f}]"


def pval(p, idi):
    if pd.isna(p):
        return "—"
    return ("< 0,001" if idi == "es" else "< 0.001") if p < 0.001 else num(p, 3, idi)


def d_ic(d, c, idi):
    return f"{num(d, 2, idi)} {ic(c, idi)}"


def nombre_prod(p):
    p = str(p)
    m = re.search(r"T(\d{3}[AD])_F(\d{3})", p)
    if p.startswith("S1_"):
        return {"0B32": "Sentinel-1 025D", "9346": "Sentinel-1 033A"}.get(p[-4:], p)
    if p.startswith("UCSD_"):
        s = p.split("_")
        return f"{s[1].replace('ALOS2', 'ALOS-2')} {s[2][1:]} (UCSD)"
    if m:
        return f"NISAR {m.group(1)} F{m.group(2)}"
    return p


def diag(t, idi):
    t = str(t); out = []
    if "menos de 1 franja" in t:
        out.append("< 1 franja entre p2 y p98" if idi == "es" else "< 1 fringe between p2 and p98")
    m = re.search(r"(\d+) % de la huella es MAR", t)
    if m:
        out.append(f"mar = {m.group(1)} % de la huella" if idi == "es" else f"sea = {m.group(1)}% of footprint")
    if t.startswith("solo"):
        m = re.search(r"solo (\d+) %", t)
        out.append(f"solo {m.group(1)} % de píxeles coherentes" if idi == "es" else f"only {m.group(1)}% coherent pixels")
    if t.startswith("OK"):
        out.append("sin observaciones" if idi == "es" else "no issues")
    return "; ".join(out)


def leer(n):
    return pd.read_csv(f"{SUP}/{n}_es.csv")


# ---------------------------------------------------------------- tablas
def tabla(n, idi):
    es = idi == "es"
    L = lambda a, b: a if es else b
    if n == 1:
        d = leer("TablaS1_calidad")
        h = [L("Producto", "Product"), L("Iono. restada", "Iono. removed"), L("Cobertura (%)", "Coverage (%)"),
             L("Huella en tierra (%)", "Footprint on land (%)"), L("Coh ≥ 0,3 tierra (%)", "Coh ≥ 0.3 land (%)"),
             L("Coh ≥ 0,3 mar (%)", "Coh ≥ 0.3 sea (%)"), L("Franjas p2–p98", "Fringes p2–p98"), "SNR",
             L("Ruido campo lejano (mm)", "Far-field noise (mm)"), L("Diagnóstico", "Diagnosis")]
        r = [[nombre_prod(x.producto), L("Sí", "Yes") if x.ionosfera_restada else "No", num(x.cobertura_pct, 1, idi),
              num(x.huella_en_tierra_pct, 1, idi), num(x.coh_sobre_umbral_en_tierra_pct, 1, idi),
              num(x.coh_sobre_umbral_en_mar_pct, 1, idi), num(x.franjas_p2_p98, 1, idi),
              num(x.relacion_senal_ruido, 1, idi), num(x.ruido_campo_lejano_mm, 1, idi), diag(x.diagnostico, idi)]
             for x in d.itertuples()]
        w = [1.6, .7, .8, .8, .8, .8, .8, .6, .9, 2.4]
    elif n == 2:
        d = leer("TablaS2_mosaicos")

        def mos(m):
            fam = ("ALOS-2 (UCSD)" if m.startswith("ALOS2UCSD") else "NISAR (UCSD)" if m.startswith("NISARUCSD")
                   else "Sentinel-1" if m.startswith("S1_") else "NISAR")
            return f"{fam} {'ASC' if '_ASC_' in m else 'DESC'}"
        met = {"campo lejano": L("campo lejano", "far field"), "solape": L("solape", "overlap")}
        h = [L("Mosaico", "Mosaic"), L("Producto", "Product"), L("Par (ref.–sec.)", "Pair (ref.–sec.)"),
             L("Base (días)", "Baseline (days)"), L("Días tras el sismo", "Days after quake"), L("% del mosaico", "% of mosaic"),
             L("Desfase (mm)", "Offset (mm)"), L("Método", "Method"), L("RMS solape (mm)", "Overlap RMS (mm)"),
             L("MAD solape (mm)", "Overlap MAD (mm)")]
        r = [[mos(x.mosaico), nombre_prod(x.producto), f"{x.fecha_ref} – {x.fecha_sec}", str(x.linea_base_dias),
              str(x.dias_post_sismo_en_la_ventana), num(x.pct_pixeles_del_mosaico, 1, idi), num(x.desfase_aplicado_mm, 1, idi),
              met.get(x.metodo_desfase, x.metodo_desfase), num(x.rms_solape_mm, 1, idi), num(x.mad_solape_mm, 1, idi)]
             for x in d.itertuples()]
        w = [1.2, 1.5, 1.5, .6, .6, .6, .7, .8, .7, .7]
    elif n == 3:
        d = leer("TablaS3_comparaciones")
        sesgo = "sesgo_UCSD_menos_propio_mm" if "sesgo_UCSD_menos_propio_mm" in d.columns else "sesgo_UCSD_menos_propio_cm"
        h = [L("Comparación", "Comparison"), L("Componente / pasada", "Component / track"), L("Píxeles comunes", "Common pixels"),
             L("Sesgo (mm)", "Bias (mm)"), "RMSE (mm)", "MAD (mm)", "R²", L("Pendiente", "Slope"),
             L("Dentro de ±20 mm (%)", "Within ±20 mm (%)")]
        r, r0 = [], []
        for x in d.to_dict("records"):
            if isinstance(x.get("componente"), str):
                r.append([L("Banda L − C (tierra; GACOS)", "L − C band (land; GACOS)"),
                          L(x["componente"], {"Este": "East", "Vertical": "Up"}[x["componente"]]),
                          entero(x["n_comun"], idi), num(x["sesgo_L_menos_C_mm"], 1, idi), num(x["rmse_mm"], 1, idi),
                          num(x["mad_mm"], 1, idi), num(x["r2"], 2, idi), num(x["pendiente"], 2, idi), "—"])
            else:
                r.append([L("NISAR propio (GACOS) frente a UCSD (LOS)", "Own NISAR (GACOS) vs UCSD (LOS)"), x["track"],
                          entero(x["n_celdas"], idi), num(x[sesgo], 1, idi), num(x["rmse_mm"], 1, idi), "—",
                          num(x["r2"], 2, idi), num(x["pendiente"], 2, idi), num(x["dentro_20mm_pct"], 1, idi)])
                if "rmse_mm_sin_tropo" in x and pd.notna(x.get("rmse_mm_sin_tropo")):
                    r0.append([L("NISAR propio sin troposfera frente a UCSD (LOS)", "Own NISAR without troposphere vs UCSD (LOS)"),
                               x["track"], entero(x["n_celdas"], idi), num(x.get(sesgo + "_sin_tropo"), 1, idi),
                               num(x["rmse_mm_sin_tropo"], 1, idi), "—", num(x.get("r2_sin_tropo"), 2, idi),
                               num(x.get("pendiente_sin_tropo"), 2, idi), num(x.get("dentro_20mm_pct_sin_tropo"), 1, idi)])
        r += r0
        w = [1.9, 1.0, .9, .8, .8, .7, .6, .7, .9]
    elif n == 8:
        d = leer("TablaS8_danio_por_distancia")
        var_en = {"Distancia a la falla (km)": "Distance to fault (km)", "Distancia a San Sebastián (km)": "Distance to San Sebastián (km)",
                  "Gradiente LOS banda C (mm/km)": "C-band LOS gradient (mm/km)", "Gradiente LOS banda L (mm/km)": "L-band LOS gradient (mm/km)"}
        h = [L("Variable", "Variable"), L("Mediana D", "Median D"), L("Mediana Da", "Median Da"), L("Mediana S", "Median U"),
             L("n (D / Da / S)", "n (D / Da / U)"), "H", "p", L("δ D frente a S [IC 95 %]", "δ D vs U [95% CI]"),
             L("δ Da frente a S [IC 95 %]", "δ Da vs U [95% CI]")]
        r = [[x.variable if es else var_en.get(x.variable, x.variable), num(x.mediana_destruido, 2, idi), num(x.mediana_danado, 2, idi),
              num(x.mediana_sin_dano, 2, idi), f"{entero(x.n_destruido, idi)} / {entero(x.n_danado, idi)} / {entero(x.n_sin_dano, idi)}",
              num(x.H, 1, idi), pval(x.p, idi), d_ic(x.delta_destruido_vs_sin, x.ic95_dest, idi), d_ic(x.delta_danio_vs_sin, x.ic95_danio, idi)]
             for x in d.itertuples()]
        w = [1.7, .7, .7, .7, 1.3, .6, .6, 1.2, 1.2]
    elif n == 9:
        d = leer("TablaS9_regresion_logistica")
        obj = {"danio": L("Daño (Da + D)", "Damage (Da + D)"), "destruido": L("Destruido", "Destroyed")}
        mod_en = {"distancia": "distance", "gradiente L": "L gradient", "gradiente C": "C gradient",
                  "distancia + gradiente L": "distance + L gradient", "distancia + gradientes C y L": "distance + C and L gradients"}
        var = {"log_dist": "log dist.", "grad_L_mm_km": L("grad. L", "L grad."), "grad_C_mm_km": L("grad. C", "C grad.")}

        def odds(t):
            parts = []
            for p in str(t).split(";"):
                k, v = p.strip().split(":")
                o, a, b = [float(z) for z in re.findall(r"\d+\.\d+", v)]
                parts.append(f"{var[k.strip()]}: {num(o, 2, idi)} [{num(a, 2, idi)}{'; ' if es else ', '}{num(b, 2, idi)}]")
            return "; ".join(parts)
        h = [L("Objetivo", "Target"), L("Modelo", "Model"), "n", L("n positivos", "n positive"),
             L("AUC VC espacial", "Spatial CV AUC"), L("AUC pliegues (media ± DE)", "Fold AUC (mean ± SD)"),
             L("Razón de momios por 1 DE [IC 95 %]", "Odds ratio per 1 SD [95% CI]"), "Pseudo-R²"]
        r = [[obj[x.objetivo], x.modelo if es else mod_en.get(x.modelo, x.modelo), entero(x.n, idi), entero(x.n_positivos, idi),
              num(x.auc_cv_espacial, 2, idi), f"{num(x.auc_pliegues_media, 2, idi)} ± {num(x.auc_pliegues_de, 2, idi)}",
              odds(x.razon_momios_por_1DE), num(x.pseudo_r2, 3, idi)] for x in d.itertuples()]
        w = [.9, 1.5, .7, .6, .7, .9, 2.4, .6]
    elif n == 10:
        d = leer("TablaS10_troposfera_productos")
        h = [L("Producto", "Product"), L("Píx. campo lejano", "Far-field pix."), L("RMS sin corr. (mm)", "RMS uncorr. (mm)"),
             L("Fase–altura: k (mm/km)", "Phase–elev.: k (mm/km)"), L("Fase–altura: Δ RMS VC (%)", "Phase–elev.: Δ RMS CV (%)"),
             L("Fase–altura: Δ perfil (mm)", "Phase–elev.: Δ profile (mm)"), L("GACOS: RMS (mm)", "GACOS: RMS (mm)"),
             L("GACOS: Δ RMS (%)", "GACOS: Δ RMS (%)"), L("GACOS signo opuesto: RMS (mm)", "GACOS opposite sign: RMS (mm)"),
             L("GACOS: Δ perfil (mm)", "GACOS: Δ profile (mm)")]
        r = []
        for x in d.to_dict("records"):
            tot = str(x["sensor"]).startswith("Todos")
            nom = L("Todos (agrupado por píxeles)", "All (pixel-weighted)") if tot else nombre_prod(x["producto"])
            emp = "—" if tot else (num(x["empirica_k_mm_por_km"], 0, idi) if pd.notna(x["empirica_k_mm_por_km"]) else L("no ajustable", "not fittable"))
            r.append([nom, entero(x["pix_campo_lejano"], idi), num(x["rms_sin_correccion_mm"], 1, idi), emp,
                      num(x["empirica_cambio_rms_validacion_cruzada_pct"], 1, idi), num(x["empirica_cambio_perfil_mm"], 0, idi),
                      num(x["gacos_rms_mm"], 1, idi), num(x["gacos_cambio_rms_pct"], 1, idi),
                      num(x["gacos_rms_signo_opuesto_mm"], 1, idi), num(x["gacos_cambio_perfil_mm"], 1, idi)])
        w = [1.6, .7, .7, .8, .8, .8, .7, .7, .9, .8]
    elif n == 11:
        d = leer("TablaS11_troposfera_C_vs_L")
        cor_en = {"Sin corrección": "No correction", "Regresión fase–altura": "Phase–elevation regression", "GACOS (adoptada)": "GACOS (adopted)"}
        h = [L("Corrección", "Correction"), L("Componente", "Component"), L("Píxeles comunes", "Common pixels"), "R²",
             L("Pendiente", "Slope"), L("Sesgo L − C (mm)", "L − C bias (mm)"), "RMSE (mm)", "MAD (mm)"]
        r = [[x.correccion if es else cor_en.get(x.correccion, x.correccion),
              x.componente if es else {"Este": "East", "Vertical": "Up"}.get(x.componente, x.componente),
              entero(x.n_comun, idi), num(x.r2, 2, idi), num(x.pendiente, 2, idi), num(x.sesgo_L_menos_C_mm, 1, idi),
              num(x.rmse_mm, 1, idi), num(x.mad_mm, 1, idi)] for x in d.itertuples()]
        w = [1.8, .9, .9, .6, .7, .9, .8, .7]
    return h, r, w


NOTA = {"es": "D: destruido; Da: dañado; S: sin daño. Escenas Umbra: 48° (mirada izquierda) y 27° (mirada derecha).",
        "en": "D: destroyed; Da: damaged; U: undamaged. Umbra scenes: 48° (left-looking) and 27° (right-looking)."}


# ---------------------------------------------------------------- Word: utilidades
def _borde(tblPr):
    b = OxmlElement("w:tblBorders")
    for k in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{k}")
        for a, v in (("w:val", "single"), ("w:sz", "4"), ("w:space", "0"), ("w:color", "000000")):
            e.set(qn(a), v)
        b.append(e)
    tblPr.append(b)


def _celda(c, txt, ancho, cab=False):
    tcPr = c._tc.get_or_add_tcPr()
    tw = OxmlElement("w:tcW"); tw.set(qn("w:w"), str(ancho)); tw.set(qn("w:type"), "dxa"); tcPr.append(tw)
    if cab:
        sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), "dce3ec"); tcPr.append(sh)
    p = c.paragraphs[0]
    p.paragraph_format.space_after = 0; p.paragraph_format.space_before = 0
    run = p.add_run(txt); run.font.size = docx.shared.Pt(7); run.bold = cab


def crear_tabla(doc, h, r, w, total=10080):
    t = doc.add_table(rows=1 + len(r), cols=len(h))
    tblPr = t._tbl.tblPr
    tw = OxmlElement("w:tblW"); tw.set(qn("w:w"), str(total)); tw.set(qn("w:type"), "dxa"); tblPr.append(tw)
    jc = OxmlElement("w:jc"); jc.set(qn("w:val"), "center"); tblPr.append(jc)
    _borde(tblPr)
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tblPr.append(lay)
    anchos = [int(total * x / sum(w)) for x in w]
    for gc, a in zip(t._tbl.tblGrid.findall(qn("w:gridCol")), anchos):
        gc.set(qn("w:w"), str(a))
    for j, x in enumerate(h):
        _celda(t.rows[0].cells[j], x, anchos[j], cab=True)
    trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    for i, fila in enumerate(r, 1):
        for j, x in enumerate(fila):
            _celda(t.rows[i].cells[j], str(x), anchos[j])
    return t


def texto(p):
    return "".join(t.text or "" for t in p.iter(qn("w:t")))


def poner_texto(p, txt):
    """Deja el párrafo con un solo texto, conservando el formato del primer run."""
    rs = p.findall(qn("w:r"))
    for r_ in rs[1:]:
        p.remove(r_)
    if not rs:
        r_ = OxmlElement("w:r"); p.append(r_); rs = [r_]
    for t in rs[0].findall(qn("w:t"))[1:]:
        rs[0].remove(t)
    t = rs[0].find(qn("w:t"))
    if t is None:
        t = OxmlElement("w:t"); rs[0].append(t)
    t.text = txt
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")


def reemplazar(doc, viejo, nuevo, obligatorio=True):
    """Reemplaza texto aunque esté repartido en varios w:t (marca intermedia para no entrar en bucle)."""
    MARCA = "⁣MARCA⁣"
    hechos = 0
    for paso_v, paso_n in ((viejo, MARCA), (MARCA, nuevo)):
        for p in doc.element.body.iter(qn("w:p")):
            ts = list(p.iter(qn("w:t")))
            tx = "".join(t.text or "" for t in ts)
            while paso_v in tx:
                i = tx.index(paso_v); j = i + len(paso_v); pos = 0; puesto = False
                for t in ts:
                    s = t.text or ""; a, b = pos, pos + len(s); pos = b
                    if b <= i or a >= j:
                        continue
                    ini = max(i, a) - a; fin = min(j, b) - a
                    t.text = s[:ini] + ("" if puesto else paso_n) + s[fin:]
                    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                    puesto = True
                tx = "".join(t.text or "" for t in ts)
                if paso_v == viejo:
                    hechos += 1
    if obligatorio and not hechos:
        print(f"   [!] NO ENCONTRADO (revisar a mano): {viejo[:90]}")
    return hechos


def parrafo_que_empieza(doc, inicio):
    for p in doc.element.body.iter(qn("w:p")):
        if texto(p).startswith(inicio):
            return p
    return None


def tabla_despues(cap):
    e = cap.getnext()
    while e is not None and e.tag == qn("w:p") and not texto(e).strip():
        e = e.getnext()
    return e if e is not None and e.tag == qn("w:tbl") else None


# ---------------------------------------------------------------- 1) figuras
FIGS = {"4": "figuras/Fig04_LOS_C_vs_L", "5": "figuras/Fig05_este_vertical", "6": "figuras/Fig06_perfil",
        "10": "figuras/Fig10_danio_deformacion", "S3": "suplementario/FigS3_franjas_con_UCSD",
        "S4": "suplementario/FigS4_LOS_con_UCSD", "S5": "suplementario/FigS5_perfil_con_UCSD", "S6": "suplementario/FigS6_mosaico_NISAR"}


def cambiar_figuras(doc, idi):
    ult = None
    for p in doc.element.body.iter(qn("w:p")):
        for b in p.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip"):
            ult = b.get(qn("r:embed"))
        m = re.match(r"(Figura|Figure) (S?\d+)\.", texto(p))
        if m and ult:
            fid = m.group(2); rid, ult = ult, None
            if fid in ("5", "6"):                       # por contenido: el perfil y la descomposición cambiaron de número
                base_ = "figuras/Fig05_perfil" if re.search(r"Perfil|profile", texto(p)) else "figuras/Fig06_este_vertical"
                if not os.path.exists(f"{ART}/{base_}_{idi}.png"):
                    base_ = FIGS[fid]
            elif fid in FIGS:
                base_ = FIGS[fid]
            else:
                continue
            nueva = f"{ART}/{base_}_{idi}.png"
            if not os.path.exists(nueva):
                print(f"   [!] falta {nueva}"); continue
            parte = doc.part.related_parts[rid]
            viejo = Image.open(io.BytesIO(parte.blob))
            im = Image.open(nueva).convert("RGB").resize(viejo.size, Image.LANCZOS)
            buf = io.BytesIO()
            fmt = "PNG" if parte.partname.endswith(".png") else "JPEG"
            im.save(buf, fmt, **({"quality": 92} if fmt == "JPEG" else {}))
            parte._blob = buf.getvalue()
            print(f"   figura {fid} ← {os.path.basename(nueva)}")


# ---------------------------------------------------------------- 2) Tabla 2
def tabla2(doc, idi):
    es = idi == "es"
    cap = parrafo_que_empieza(doc, "Tabla 2." if es else "Table 2.")
    t = tabla_despues(cap) if cap is not None else None
    if t is None:
        print("   [!] Tabla 2 no encontrada"); return
    d = pd.read_csv(f"{TAB}/Tabla2_procesamiento_es.csv")
    clave = {}
    for x in d.to_dict("records"):
        m = re.search(r"_F(\d{3})_", str(x["producto"]))
        clave[(str(x["sensor"]), f"{x['track']}" + (f" F{m.group(1)}" if m else ""))] = x
    filas = t.findall(qn("w:tr"))
    cab = [texto(c) for c in filas[0].findall(qn("w:tc"))]
    for i, c in enumerate(filas[0].findall(qn("w:tc"))):
        if cab[i] in ("Ionosfera", "Ionosphere"):
            for p in c.iter(qn("w:p")):
                poner_texto(p, "Ionosfera y troposfera" if es else "Ionosphere and troposphere"); break
    for tr in filas[1:]:
        tcs = tr.findall(qn("w:tc"))
        celdas = [texto(c) for c in tcs]
        x = clave.get((celdas[0], celdas[1]))
        if x is None or celdas[0].endswith("(UCSD)"):
            continue
        io_ = ("no aplica (banda C); troposfera: GACOS" if es else "not applicable (C-band); troposphere: GACOS") \
            if celdas[0] == "Sentinel-1" else ("corregida (división espectral, GUNW); troposfera: GACOS" if es
                                               else "corrected (split spectrum, GUNW); troposphere: GACOS")
        off = num(x["offset_referencia_mm"], 1, idi) if pd.notna(x["offset_referencia_mm"]) else ("sin ref." if es else "not ref.")
        for j, v in ((2, io_), (3, off)):
            for p in tcs[j].iter(qn("w:p")):
                poner_texto(p, v); break
    print("   Tabla 2 actualizada")


# ---------------------------------------------------------------- 3) tablas S
def rehacer_tabla(doc, idi, n):
    cap = parrafo_que_empieza(doc, f"Tabla S{n}." if idi == "es" else f"Table S{n}.")
    if cap is None:
        print(f"   [!] pie de la Tabla S{n} no encontrado"); return None
    vieja = tabla_despues(cap)
    h, r, w = tabla(n, idi)
    t = crear_tabla(doc, h, r, w)
    if vieja is not None:
        vieja.addprevious(t._tbl); vieja.getparent().remove(vieja)
    else:
        cap.addnext(t._tbl)
    print(f"   Tabla S{n} rehecha ({len(r)} filas)")
    return cap


CAP = {
    "es": {10: "Tabla S10. Corrección troposférica por producto. RMS: error cuadrático medio del LOS en el campo lejano (> 20 km de las fallas, tierra, coherencia ≥ 0,3), respecto de su mediana. Regresión fase–altura (no adoptada): pendiente k, cambio del RMS con validación cruzada en damero de 10 km y cambio a lo largo del perfil de 66,95° O. GACOS (adoptada): RMS tras la corrección, su cambio, RMS con el signo opuesto (control) y cambio del perfil. Δ RMS: cambio relativo del RMS (positivo = aumenta). Última fila: RMS agrupado ponderado por el número de píxeles.",
           11: "Tabla S11. Acuerdo entre las bandas L y C en las componentes Este y Vertical (píxeles de tierra comunes) sin corrección troposférica, con la regresión fase–altura y con GACOS (adoptada en el artículo)."},
    "en": {10: "Table S10. Tropospheric correction per product. RMS: root-mean-square far-field LOS (> 20 km from the faults, land, coherence ≥ 0.3) about its median. Phase–elevation regression (not adopted): slope k, change in RMS under 10 km checkerboard cross-validation, and change along the 66.95° W profile. GACOS (adopted): RMS after correction, its change, RMS with the opposite sign (control), and profile change. Δ RMS: relative change in RMS (positive = increase). Last row: pooled RMS weighted by pixel count.",
           11: "Table S11. Agreement between L- and C-band in the East and Up components (common land pixels) without tropospheric correction, with the phase–elevation regression, and with GACOS (adopted in the article)."},
}


def anadir_s10_s11(doc, idi):
    if parrafo_que_empieza(doc, "Tabla S10." if idi == "es" else "Table S10.") is not None:
        for n in (10, 11):
            rehacer_tabla(doc, idi, n)
        return
    cap9 = parrafo_que_empieza(doc, "Tabla S9." if idi == "es" else "Table S9.")
    t9 = tabla_despues(cap9)
    ancla = t9
    sig = t9.getnext()
    if sig is not None and sig.tag == qn("w:p") and texto(sig).startswith(NOTA[idi][:10]):
        ancla = sig
    for n in (10, 11):
        cap = copy.deepcopy(cap9); poner_texto(cap, CAP[idi][n])
        ancla.addnext(cap)
        h, r, w = tabla(n, idi)
        t = crear_tabla(doc, h, r, w)
        cap.addnext(t._tbl)
        esp = OxmlElement("w:p"); t._tbl.addnext(esp)
        ancla = esp
        print(f"   Tabla S{n} añadida ({len(r)} filas)")


# ---------------------------------------------------------------- 4) texto
def insertar_parrafo_despues(p, txt):
    n = copy.deepcopy(p); poner_texto(n, txt); p.addnext(n); return n


TXT = {"es": [
    ("En NISAR se restó la pantalla ionosférica estimada por división espectral (Gomba et al., 2016) que incluye el GUNW.",
     "En NISAR se restó la pantalla ionosférica estimada por división espectral (Gomba et al., 2016) que incluye el GUNW. La troposfera se corrigió en Sentinel-1 y NISAR con los mapas de retraso troposférico cenital (ZTD) de GACOS (Yu et al., 2018), que se calculan con un modelo meteorológico y no con el interferograma: a cada interferograma se le aplicó la diferencia de ZTD entre sus dos fechas proyectada a la línea de vista (ΔZTD / cos θ; Texto S1)."),
    ("la costura entre las pasadas 162A y 061A bajó de 148 a 28 mm", "la costura entre las pasadas 162A y 061A bajó de 148 a 36 mm"),
    ("la componente Este de banda L reproduce la de banda C (R² = 0,57), pero es en promedio un 50 % mayor (pendiente = 1,50; sesgo L − C = −104 mm; RMSE = 165 mm), en concordancia con el perfil. La componente Vertical está mal resuelta (R² = 0,21; pendiente = 0,32; RMSE = 45 mm)",
     "la componente Este de banda L reproduce la de banda C (R² = 0,62), pero es en promedio un 59 % mayor (pendiente = 1,59; sesgo L − C = −97 mm; RMSE = 159 mm), en concordancia con el perfil. La componente Vertical está mal resuelta (R² = 0,28; pendiente = 0,45; RMSE = 38 mm)"),
    ("AUC = 0,47 para la distancia, 0,53 para el gradiente en banda L, 0,47 para el gradiente en banda C y 0,49 para la combinación de las tres variables",
     "AUC = 0,47 para la distancia, 0,54 para el gradiente en banda L, 0,47 para el gradiente en banda C y 0,50 para la combinación de las tres variables"),
    ("NISAR registra un desplazamiento cerca de 1,5 veces mayor que Sentinel-1", "NISAR registra un desplazamiento cerca de 1,6 veces mayor que Sentinel-1"),
    ("coincide con el relieve más pronunciado, y los productos de Sentinel-1 no tienen corrección troposférica. Un retraso troposférico estratificado, que se correlaciona con la altura, puede producir una señal de este tamaño en un par de 7 días sobre más de 2000 m de desnivel (Doin et al., 2009). NISAR, con corrección ionosférica, no reproduce esa señal. Una corrección empírica fase–altura no permitió aislarla, porque en esta costa la altura está correlacionada con la deformación (Texto S1); confirmarlo requiere un modelo meteorológico independiente de los datos, como GACOS (Yu et al., 2018).",
     "coincide con el relieve más pronunciado, y NISAR no lo reproduce. La corrección con GACOS mejora el acuerdo vertical entre bandas (R² de 0,21 a 0,28; RMSE de 45 a 38 mm; Tabla S11), pero no lo resuelve: el modelo meteorológico, de 0,1°, no capta las variaciones del retraso de pequeña escala, y un retraso residual que se correlaciona con la altura puede producir una señal de este tamaño en un par de 7 días sobre más de 2000 m de desnivel (Doin et al., 2009). Una corrección empírica fase–altura no sirve para aislarlo, porque en esta costa la altura está correlacionada con la deformación (Texto S1)."),
    ("Los productos estándar de Sentinel-1 no incluyen corrección troposférica, que afecta sobre todo a la componente Vertical; por eso esa componente no se interpreta tectónicamente, mientras que la componente Este, base de las conclusiones, es consistente entre bandas. Se probó además una corrección empírica fase–altura (Doin et al., 2009) con el DEM de HyP3, ajustada solo en el campo lejano y validada en bloques independientes de 10 km (Texto S1; Fig. S11). No se adoptó: solo tres de ocho productos tenían relieve suficiente en el campo lejano; en Sentinel-1 025D el error de validación aumentó de 39 a 48 mm y el perfil cambió hasta 219 mm, y el acuerdo de la componente Vertical entre bandas empeoró (R² de 0,21 a 0,01). El relieve costero corre paralelo a la falla, por lo que la altura está correlacionada con la deformación; una corrección con un modelo meteorológico independiente de los datos (GACOS; Yu et al., 2018) queda como trabajo futuro.",
     "La troposfera se corrigió con GACOS y el resultado se comparó con la ausencia de corrección y con una regresión empírica fase–altura (Texto S1; Tablas S10 y S11; Fig. S11). GACOS redujo el error del campo lejano, agrupado por píxeles, de 25,7 a 21,9 mm, mejoró el acuerdo entre bandas y cambió el perfil de 66,95° O solo 14–15 mm; la regresión empírica, en cambio, modificó el perfil hasta 219 mm, porque el relieve costero corre paralelo a la falla y la altura está correlacionada con la deformación. Aun con GACOS, la componente Vertical sigue mal resuelta y no se interpreta tectónicamente, mientras que la componente Este, base de las conclusiones, muestra el mismo patrón y la misma relación entre bandas con las tres opciones (Tabla S11)."),
    ("la prueba de corrección troposférica (Texto S1 y Fig. S11)", "la corrección troposférica (Texto S1 y Fig. S11)"),
    ("y regresiones logísticas (Tabla S9).", "regresiones logísticas (Tabla S9) y la comparación de las correcciones troposféricas por producto y entre bandas (Tablas S10 y S11)."),
    ("Texto S1. Prueba de corrección troposférica", "Texto S1. Corrección troposférica: sin corrección, regresión fase–altura y GACOS"),
    ("Para evaluar el efecto de la troposfera estratificada se aplicó una corrección empírica fase–altura (Doin et al., 2009).",
     "Se compararon tres opciones (Tablas S10 y S11): sin corrección troposférica, una corrección empírica fase–altura (Doin et al., 2009) y la corrección con GACOS (Yu et al., 2018), que es la adoptada en el artículo. Para la corrección empírica,"),
    ("En cada interferograma de Sentinel-1 y NISAR se ajustó", "en cada interferograma de Sentinel-1 y NISAR se ajustó"),
    ("La corrección se evaluó con cuatro criterios", "Las correcciones se evaluaron con cuatro criterios"),
    ("calculado en bloques de 10 km no usados en el ajuste (validación cruzada en damero);",
     "calculado, para la regresión, en bloques de 10 km no usados en el ajuste (validación cruzada en damero) y, para GACOS, que no se ajusta a los datos, en todo el campo lejano;"),
    ("Figura S11. Prueba de corrección troposférica empírica:", "Figura S11. Prueba de corrección troposférica empírica (no adoptada):"),
    ("y la Vertical queda mal resuelta (R² = 0,21).", "y la Vertical queda mal resuelta (R² = 0,28)."),
    ("predicen el daño (AUC = 0,47–0,53)", "predicen el daño (AUC = 0,47–0,54)"),
], "en": [
    ("For NISAR, we subtracted the split-spectrum ionospheric screen (Gomba et al., 2016) included in the GUNW.",
     "For NISAR, we subtracted the split-spectrum ionospheric screen (Gomba et al., 2016) included in the GUNW. We corrected the troposphere of Sentinel-1 and NISAR with GACOS zenith tropospheric delay (ZTD) maps (Yu et al., 2018), which are computed from a weather model rather than from the interferogram: to each interferogram we applied the ZTD difference between its two dates projected to the line of sight (ΔZTD / cos θ; Text S1)."),
    ("the seam between tracks 162A and 061A dropped from 148 to 28 mm", "the seam between tracks 162A and 061A dropped from 148 to 36 mm"),
    ("the L-band East component reproduces the C-band one (R² = 0.57) but is on average 50% larger (slope = 1.50; L − C bias = −104 mm; RMSE = 165 mm), consistent with the profile. The Up component is poorly resolved (R² = 0.21; slope = 0.32; RMSE = 45 mm)",
     "the L-band East component reproduces the C-band one (R² = 0.62) but is on average 59% larger (slope = 1.59; L − C bias = −97 mm; RMSE = 159 mm), consistent with the profile. The Up component is poorly resolved (R² = 0.28; slope = 0.45; RMSE = 38 mm)"),
    ("AUC = 0.47 for distance, 0.53 for the L-band gradient, 0.47 for the C-band gradient, and 0.49 for the combination of the three variables",
     "AUC = 0.47 for distance, 0.54 for the L-band gradient, 0.47 for the C-band gradient, and 0.50 for the combination of the three variables"),
    ("NISAR records a displacement about 1.5 times larger than Sentinel-1", "NISAR records a displacement about 1.6 times larger than Sentinel-1"),
    ("coincides with the steepest relief, and the Sentinel-1 products have no tropospheric correction. A stratified tropospheric delay, which correlates with elevation, can produce a signal of this size in a 7-day pair over more than 2000 m of relief (Doin et al., 2009). NISAR, with ionospheric correction, does not reproduce this signal. An empirical phase–elevation correction could not isolate it, because elevation is correlated with deformation along this coast (Text S1); confirming it requires a weather model independent of the radar data, such as GACOS (Yu et al., 2018).",
     "coincides with the steepest relief, and NISAR does not reproduce it. The GACOS correction improves the vertical agreement between bands (R² from 0.21 to 0.28; RMSE from 45 to 38 mm; Table S11) but does not resolve it: the 0.1° weather model does not capture small-scale variations of the delay, and a residual delay that correlates with elevation can produce a signal of this size in a 7-day pair over more than 2000 m of relief (Doin et al., 2009). An empirical phase–elevation correction cannot isolate it, because elevation is correlated with deformation along this coast (Text S1)."),
    ("The standard Sentinel-1 products do not include a tropospheric correction, which mainly affects the Up component; this component is therefore not interpreted tectonically, whereas the East component, on which the conclusions rest, is consistent between bands. We also tested an empirical phase–elevation correction (Doin et al., 2009) with the HyP3 DEM, fitted only in the far field and validated on independent 10 km blocks (Text S1; Fig. S11). We did not adopt it: only three of eight products had enough relief in the far field; for Sentinel-1 025D the validation error increased from 39 to 48 mm and the profile changed by up to 219 mm, and the agreement of the Up component between bands worsened (R² from 0.21 to 0.01). The coastal relief runs parallel to the fault, so elevation is correlated with deformation; a correction with a weather model independent of the data (GACOS; Yu et al., 2018) remains future work.",
     "We corrected the troposphere with GACOS and compared the result with no correction and with an empirical phase–elevation regression (Text S1; Tables S10 and S11; Fig. S11). GACOS reduced the pixel-weighted far-field error from 25.7 to 21.9 mm, improved the agreement between bands, and changed the 66.95° W profile by only 14–15 mm, whereas the empirical regression changed the profile by up to 219 mm, because the coastal relief runs parallel to the fault and elevation is correlated with deformation. Even with GACOS, the Up component remains poorly resolved and is not interpreted tectonically, whereas the East component, on which the conclusions rest, shows the same pattern and the same relation between bands with all three options (Table S11)."),
    ("the tropospheric-correction test (Text S1 and Fig. S11)", "the tropospheric correction (Text S1 and Fig. S11)"),
    ("and logistic regressions (Table S9).", "logistic regressions (Table S9), and the comparison of tropospheric corrections per product and between bands (Tables S10 and S11)."),
    ("Text S1. Tropospheric correction test", "Text S1. Tropospheric correction: none, phase–elevation regression, and GACOS"),
    ("To assess the effect of the stratified troposphere, we applied an empirical phase–elevation correction (Doin et al., 2009).",
     "We compared three options (Tables S10 and S11): no tropospheric correction, an empirical phase–elevation correction (Doin et al., 2009), and the GACOS correction (Yu et al., 2018), which is the one adopted in the article. For the empirical correction,"),
    ("For each Sentinel-1 and NISAR interferogram, we fitted", "for each Sentinel-1 and NISAR interferogram we fitted"),
    ("The correction was assessed with four criteria", "The corrections were assessed with four criteria"),
    ("computed on 10 km blocks not used in the fit (checkerboard cross-validation);",
     "computed, for the regression, on 10 km blocks not used in the fit (checkerboard cross-validation) and, for GACOS, which is not fitted to the data, over the whole far field;"),
    ("Figure S11. Empirical tropospheric-correction test:", "Figure S11. Empirical tropospheric-correction test (not adopted):"),
    ("is poorly resolved (R² = 0.21). In forest", "is poorly resolved (R² = 0.28). In forest"),
    ("predicts damage (AUC = 0.47–0.53)", "predicts damage (AUC = 0.47–0.54)"),
]}

S1_FINAL = {
    "es": ("La corrección no se adoptó porque no cumplió los criterios 2 y 4.", [
        "La corrección empírica no se adoptó porque no cumplió los criterios 2 y 4. En esta costa el relieve del Ávila corre paralelo a la falla de San Sebastián, de modo que la altura está correlacionada con la deformación cosísmica y la regresión absorbe parte de la señal tectónica. GACOS evita este problema porque calcula el retraso troposférico cenital (ZTD) con el modelo HRES del ECMWF (0,1°, 6 h) y un modelo de descomposición troposférica iterativa, sin usar el interferograma (Yu et al., 2018). Se solicitaron mapas de ZTD para cada fecha y hora de paso (10,0–11,0° N, 68,3–66,1° O); en cada interferograma se calculó ΔZTD = ZTD(fecha secundaria) − ZTD(fecha de referencia), se remuestreó a la grilla del producto y se sumó a la LOS como ΔZTD / cos θ, con θ el ángulo de incidencia local.",
        "Con GACOS, el error del campo lejano bajó de 50,1 a 39,6 mm en Sentinel-1 025D, el producto más ruidoso, y cambió menos de 1 mm en los demás (de −0,7 a +0,6 mm; Tabla S10); agrupado por píxeles, pasó de 25,7 a 21,9 mm (−15 %). Con el signo opuesto el error empeoró en cuatro de seis productos, lo que confirma la convención de signo. El perfil cambió 13,6–15,3 mm, por debajo del umbral de 40 mm, y el acuerdo entre bandas mejoró en ambas componentes (Este: R² de 0,57 a 0,62; Vertical: R² de 0,21 a 0,28 y RMSE de 45 a 38 mm; Tabla S11). Contar los productos que mejoran daría solo tres de seis, pero ese conteo trata igual cambios menores de 1 mm que la mejora de 10,5 mm de Sentinel-1 025D; por el error agrupado, el acuerdo entre bandas y la estabilidad del perfil, GACOS se adoptó para todos los resultados del artículo. Los cuadros NISAR 126D F084 y 162A F006 no tienen píxeles de campo lejano y no pudieron validarse."]),
    "en": ("We did not adopt the correction because it failed criteria 2 and 4.", [
        "We did not adopt the empirical correction because it failed criteria 2 and 4. Along this coast, the Ávila range runs parallel to the San Sebastián fault, so elevation is correlated with coseismic deformation and the regression absorbs part of the tectonic signal. GACOS avoids this problem because it computes the zenith tropospheric delay (ZTD) from the ECMWF HRES model (0.1°, 6 h) and an iterative tropospheric decomposition model, without using the interferogram (Yu et al., 2018). We requested ZTD maps for each acquisition date and overpass time (10.0–11.0° N, 68.3–66.1° W); for each interferogram we computed ΔZTD = ZTD(secondary) − ZTD(reference), resampled it to the product grid, and added it to the LOS as ΔZTD / cos θ, where θ is the local incidence angle.",
        "With GACOS, the far-field error decreased from 50.1 to 39.6 mm for Sentinel-1 025D, the noisiest product, and changed by less than 1 mm for the others (−0.7 to +0.6 mm; Table S10); pooled by pixels, it went from 25.7 to 21.9 mm (−15%). With the opposite sign, the error worsened in four of six products, confirming the sign convention. The profile changed by 13.6–15.3 mm, below the 40 mm threshold, and the agreement between bands improved in both components (East: R² from 0.57 to 0.62; Up: R² from 0.21 to 0.28 and RMSE from 45 to 38 mm; Table S11). Counting the products that improve would give only three of six, but that count weighs changes smaller than 1 mm the same as the 10.5 mm improvement for Sentinel-1 025D; on the basis of the pooled error, the agreement between bands, and the stability of the profile, we adopted GACOS for all results in the article. NISAR frames 126D F084 and 162A F006 have no far-field pixels and could not be validated."]),
}
DATOS = {"es": ("• Fallas activas: GEM", "• Retraso troposférico: Generic Atmospheric Correction Online Service for InSAR (GACOS), http://www.gacos.net (último acceso diciembre de 2026)."),
         "en": ("• Active faults: GEM", "• Tropospheric delay: Generic Atmospheric Correction Online Service for InSAR (GACOS), http://www.gacos.net (last accessed December 2026).")}


def actualizar_texto(doc, idi):
    for a, b in TXT[idi]:
        reemplazar(doc, a, b)
    inicio, nuevos = S1_FINAL[idi]
    p = parrafo_que_empieza(doc, inicio)
    if p is None:
        print(f"   [!] NO ENCONTRADO (Texto S1, párrafo final): {inicio}")
    else:
        poner_texto(p, nuevos[0]); insertar_parrafo_despues(p, nuevos[1])
    ini, linea = DATOS[idi]
    p = parrafo_que_empieza(doc, ini)
    if p is not None and parrafo_que_empieza(doc, linea[:25]) is None:
        insertar_parrafo_despues(p, linea)


# ---------------------------------------------------------------- principal
for idi in ("es", "en"):
    ent = getattr(A, idi) or buscar(f"SRL_maqueta_2col_{idi}_v22.docx")
    if not ent:
        print(f"❌ no encontré SRL_maqueta_2col_{idi}_v22.docx en Drive (use --{idi} RUTA)"); continue
    print(f"\n== {idi.upper()} · {ent}")
    doc = docx.Document(ent)
    cambiar_figuras(doc, idi)
    tabla2(doc, idi)
    for n in (1, 2, 3, 8, 9):
        rehacer_tabla(doc, idi, n)
    anadir_s10_s11(doc, idi)
    actualizar_texto(doc, idi)
    for t in list(doc.element.body.iter(qn("w:tbl"))):          # tabla ajena pegada por error al final (ResNet/YOLO)
        if "YOLOv11m-cls" in "".join(x.text or "" for x in t.iter(qn("w:t"))):
            t.getparent().remove(t); print("   tabla ajena (ResNet/Xception/YOLO) eliminada")
    sal = ent.replace("_v22.docx", "_v23.docx")
    doc.save(sal)
    print(f"✅ {sal}")
