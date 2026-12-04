# -*- coding: utf-8 -*-
"""
Maqueta v26 (ES y EN) a partir de la v25: ecuaciones numeradas como «(Ec. 1)» / «(Eq. 1)» y citadas en el texto, en orden.
Uso en Colab:  !python "{REPO}/manuscrito/actualizar_maqueta_v26.py" --raiz "{RAIZ}"
"""
import argparse
import os
import re

import docx
from docx.oxml.ns import qn

ap = argparse.ArgumentParser()
ap.add_argument("--raiz", default="/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
ap.add_argument("--es", default=None)
ap.add_argument("--en", default=None)
A = ap.parse_args()
CARP = {"es": f"{A.raiz}/07_articulo/Español", "en": f"{A.raiz}/07_articulo/English"}
XS = "{http://www.w3.org/XML/1998/namespace}space"
OMML = "{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath"
ETQ = {"es": "Ec.", "en": "Eq."}


def reemplazar(doc, viejo, nuevo):
    n = 0
    for p in doc.element.body.iter(qn("w:p")):
        ts = list(p.iter(qn("w:t")))
        tx = "".join(t.text or "" for t in ts)
        if viejo not in tx:
            continue
        i = tx.index(viejo); j = i + len(viejo); pos = 0; puesto = False
        for t in ts:
            s = t.text or ""; a, b = pos, pos + len(s); pos = b
            if b <= i or a >= j:
                continue
            ini = max(i, a) - a; fin = min(j, b) - a
            t.text = s[:ini] + ("" if puesto else nuevo) + s[fin:]
            t.set(XS, "preserve"); puesto = True
        n += 1
    return n


TXT = {"es": [
    ("y el par cosísmico de la misma geometría:", "y el par cosísmico de la misma geometría (Ec. 1):"),
    ("y con el área bajo la curva ROC, que para dos clases se obtiene del δ de Cliff como",
     "y con el área bajo la curva ROC (AUC), que para dos clases se obtiene del δ de Cliff (Ec. 2) como"),
    ("la magnitud del gradiente horizontal del LOS (en mm/km):", "la magnitud del gradiente horizontal del LOS (en mm/km; Ec. 3):"),
    ("La pérdida de coherencia es máxima a lo largo", "La pérdida de coherencia (ΔCOH, Ec. 1) es máxima a lo largo"),
    ("El gradiente horizontal del desplazamiento en banda L supera", "El gradiente horizontal del desplazamiento en banda L (Ec. 3) supera"),
], "en": [
    ("and the coseismic pair of the same geometry:", "and the coseismic pair of the same geometry (Eq. 1):"),
    ("and with the area under the ROC curve, which for two classes follows from Cliff's δ as",
     "and with the area under the ROC curve (AUC), which for two classes follows from Cliff's δ (Eq. 2) as"),
    ("the magnitude of the horizontal LOS gradient (in mm/km):", "the magnitude of the horizontal LOS gradient (in mm/km; Eq. 3):"),
    ("Coherence loss is highest along", "Coherence loss (ΔCOH, Eq. 1) is highest along"),
    ("The horizontal L-band displacement gradient exceeds", "The horizontal L-band displacement gradient (Eq. 3) exceeds"),
]}


def etiquetas(doc, idi):
    n = 0
    for p in doc.element.body.iter(qn("w:p")):
        if p.find(".//" + OMML) is None:
            continue
        for t in p.iter(qn("w:t")):
            m = re.fullmatch(r"\s*\((\d+)\)\s*", t.text or "")
            if m:
                t.text = t.text.replace(f"({m.group(1)})", f"({ETQ[idi]} {m.group(1)})"); t.set(XS, "preserve"); n += 1
    return n


for idi in ("es", "en"):
    ent = getattr(A, idi) or f"{CARP[idi]}/SRL_maqueta_2col_{idi}_v25.docx"
    if not os.path.exists(ent):
        print(f"❌ no existe {ent}"); continue
    print(f"\n== {idi.upper()} · {ent}")
    doc = docx.Document(ent)
    print(f"   etiquetas de ecuación cambiadas: {etiquetas(doc, idi)}")
    for a, b in TXT[idi]:
        print(f"   {'✓' if reemplazar(doc, a, b) else '[!] NO ENCONTRADO'} {a[:60]}…")
    sal = ent.replace("_v25.docx", "_v26.docx")
    doc.save(sal)
    print(f"✅ {sal}")
