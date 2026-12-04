# -*- coding: utf-8 -*-
"""
Maqueta v24 (ES y EN) a partir de la v23 / Layout v24 from v23
================================================================
1) Orden de las figuras: el perfil (antes Fig. 6) se cita antes que la descomposición Este/Vertical (antes Fig. 5), así que se
   intercambian los números 5 ↔ 6 en los pies y en todas las citas del texto (el orden de las imágenes ya queda 4, 5, 6).
2) Texto del perfil, de su pie y de la discusión, con las cifras de la figura corregida con GACOS.
3) EN: «presented to Ivan Lizarazo» (como en ES) y ortografía estadounidense «facade» (también en encabezados y pies).
4) Fig. 3 (flujo) con la troposfera GACOS, R² Este 0,62 y AUC 0,47–0,54; y la frase [VERIFICAR] sobre el co-registro, resuelta con la Tabla S6.
Uso en Colab:  !python "{REPO}/manuscrito/actualizar_maqueta_v24.py" --raiz "{RAIZ}"
"""
import argparse
import os
import re
import sys

import docx
from docx.oxml.ns import qn

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ap = argparse.ArgumentParser()
ap.add_argument("--raiz", default="/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
ap.add_argument("--es", default=None)
ap.add_argument("--en", default=None)
ap.add_argument("--flujo", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "img"),
                help="carpeta con flujo_metodologia_{es,en}.png (Fig. 3 con la troposfera GACOS)")
A = ap.parse_args()
CARP = {"es": f"{A.raiz}/07_articulo/Español", "en": f"{A.raiz}/07_articulo/English"}

XS = "{http://www.w3.org/XML/1998/namespace}space"


def reemplazar_en(parrafos, viejo, nuevo):
    """Reemplazo a nivel de párrafo aunque el texto esté repartido en varios w:t."""
    n = 0
    for p in parrafos:
        ts = list(p.iter(qn("w:t")))
        tx = "".join(t.text or "" for t in ts)
        while viejo in tx:
            i = tx.index(viejo); j = i + len(viejo); pos = 0; puesto = False
            for t in ts:
                s = t.text or ""; a, b = pos, pos + len(s); pos = b
                if b <= i or a >= j:
                    continue
                ini = max(i, a) - a; fin = min(j, b) - a
                t.text = s[:ini] + ("" if puesto else nuevo) + s[fin:]
                t.set(XS, "preserve"); puesto = True
            tx = "".join(t.text or "" for t in ts); n += 1
            if nuevo.find(viejo) >= 0:
                break
    return n


def todos_los_parrafos(doc):
    ps = list(doc.element.body.iter(qn("w:p")))
    for s in doc.sections:
        for hf in (s.header, s.footer, s.first_page_header, s.first_page_footer, s.even_page_header, s.even_page_footer):
            try:
                ps += list(hf._element.iter(qn("w:p")))
            except Exception:
                pass
    return ps


RX1 = re.compile(r"(?<![A-Za-z])(Fig\.|Figs\.|Figura|Figuras|Figure|Figures)\s([56])(?![0-9])")


def intercambiar_5_6(doc):
    """Cambia 5 ↔ 6 en «Fig. 5», «Figura 6.», «Fig. 5b», etc., carácter a carácter (conserva el formato)."""
    n = 0
    for p in doc.element.body.iter(qn("w:p")):
        ts = list(p.iter(qn("w:t")))
        tx = "".join(t.text or "" for t in ts)
        pos_dig = [m.start(2) for m in RX1.finditer(tx)]
        for k in pos_dig:
            acc = 0
            for t in ts:
                s = t.text or ""
                if acc <= k < acc + len(s):
                    c = s[k - acc]
                    t.text = s[:k - acc] + {"5": "6", "6": "5"}[c] + s[k - acc + 1:]
                    t.set(XS, "preserve"); n += 1
                    break
                acc += len(s)
    return n


TXT = {"es": [
    ("aumentan de forma casi idéntica hacia la costa, de unos 40–110 mm en 10,40° N a unos 300–340 mm en 10,53° N, con curvas prácticamente superpuestas entre 10,47° y 10,53° N. Como ambos sensores difieren en longitud de onda, órbita, lado de mirada y procesamiento, este acuerdo constituye una validación cruzada independiente.",
     "aumentan hacia la costa con la misma forma, de unos 40–140 mm en 10,40° N a unos 320–340 mm en 10,53° N, y la diferencia entre ambas se reduce de unos 100 mm en 10,40° N a casi cero entre 10,52° y 10,53° N. Como ambos sensores difieren en longitud de onda, órbita, lado de mirada y procesamiento, esta convergencia constituye una validación cruzada independiente."),
    ("NISAR ascendente llega a unos −430 mm en 10,53° N y a unos −700 mm en la costa, frente a unos −270 y −350 mm en Sentinel-1 descendente.",
     "NISAR ascendente llega a unos −450 mm en 10,53° N y a unos −720 mm en la costa, frente a unos −265 y −350 mm en Sentinel-1 descendente."),
    ("coinciden casi línea por línea entre 10,47° y 10,53° N;", "tienen la misma forma y convergen hacia la costa hasta coincidir entre 10,52° y 10,53° N;"),
    ("Entre 10,53° y 10,58° N, en la franja urbana costera y en las laderas más empinadas, ninguna banda supera el umbral de coherencia.",
     "Entre 10,53° y 10,58° N, en la franja urbana costera y en las laderas más empinadas, la banda C casi no supera el umbral de coherencia, mientras que NISAR descendente conserva datos y sigue aumentando hasta unos 600 mm en la costa."),
    (", o a su mayor error residual de co-registro en las laderas [VERIFICAR].",
     "; no se explica por el co-registro, porque el error residual de la escena de 48° es igual o menor que el de la de 27° en las cinco ventanas (2,5–28,5 m frente a 7,5–28,8 m; Tabla S6)."),
    ("El acuerdo casi exacto, en forma y gradiente, entre Sentinel-1 ascendente y NISAR descendente",
     "El acuerdo en la forma, y la convergencia hacia la costa, entre Sentinel-1 ascendente y NISAR descendente"),
], "en": [
    ("increase almost identically toward the coast, from about 40–110 mm at 10.40° N to about 300–340 mm at 10.53° N, with practically overlapping curves between 10.47° and 10.53° N. Because the two sensors differ in wavelength, orbit, look side, and processing, this agreement is an independent cross-validation.",
     "increase toward the coast with the same shape, from about 40–140 mm at 10.40° N to about 320–340 mm at 10.53° N, and the difference between them decreases from about 100 mm at 10.40° N to almost zero between 10.52° and 10.53° N. Because the two sensors differ in wavelength, orbit, look side, and processing, this convergence is an independent cross-validation."),
    ("ascending NISAR reaches about −430 mm at 10.53° N and about −700 mm at the coast, versus about −270 and −350 mm for descending Sentinel-1.",
     "ascending NISAR reaches about −450 mm at 10.53° N and about −720 mm at the coast, versus about −265 and −350 mm for descending Sentinel-1."),
    ("agree almost line by line between 10.47° and 10.53° N;", "have the same shape and converge toward the coast, matching between 10.52° and 10.53° N;"),
    ("Between 10.53° and 10.58° N, in the coastal urban strip and on the steepest slopes, neither band exceeds the coherence threshold.",
     "Between 10.53° and 10.58° N, in the coastal urban strip and on the steepest slopes, C-band barely exceeds the coherence threshold, whereas descending NISAR retains data and keeps increasing to about 600 mm at the coast."),
    (", or to its larger residual co-registration error on slopes [VERIFY].",
     "; it is not explained by co-registration, because the residual error of the 48° scene is equal to or smaller than that of the 27° scene in all five windows (2.5–28.5 m versus 7.5–28.8 m; Table S6)."),
    ("The almost exact agreement, in shape and gradient, between ascending Sentinel-1 and descending NISAR",
     "The agreement in shape, and the convergence toward the coast, between ascending Sentinel-1 and descending NISAR"),
    ("Flores-Riera¹* and Ivan Lizarazo", "Flores-Riera¹* presented to Ivan Lizarazo"),
    ("Flores-Riera¹ * and Ivan Lizarazo", "Flores-Riera¹ * presented to Ivan Lizarazo"),
    ("Façade", "Facade"), ("façade", "facade"),
]}


def figura3(doc, idi):
    """Reemplaza la imagen de la Fig. 3 (diagrama de flujo) por la versión con la troposfera GACOS."""
    import io
    from PIL import Image
    nueva = os.path.join(A.flujo, f"flujo_metodologia_{idi}.png")
    if not os.path.exists(nueva):
        print(f"   [!] falta {nueva}"); return
    ult = None
    for p in doc.element.body.iter(qn("w:p")):
        for b in p.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip"):
            ult = b.get(qn("r:embed"))
        if re.match(r"(Figura|Figure) 3\.", "".join(t.text or "" for t in p.iter(qn("w:t")))) and ult:
            parte = doc.part.related_parts[ult]
            viejo = Image.open(io.BytesIO(parte.blob))
            im = Image.open(nueva).convert("RGB").resize(viejo.size, Image.LANCZOS)
            buf = io.BytesIO(); fmt = "PNG" if parte.partname.endswith(".png") else "JPEG"
            im.save(buf, fmt, **({"quality": 92} if fmt == "JPEG" else {})); parte._blob = buf.getvalue()
            print(f"   figura 3 ← {os.path.basename(nueva)}"); return


def primera_cita(doc):
    """Comprueba que las figuras se citen en orden (1, 2, 3…) en el cuerpo del texto."""
    vistos = []
    for p in doc.element.body.iter(qn("w:p")):
        tx = "".join(t.text or "" for t in p.iter(qn("w:t")))
        if re.match(r"(Figura|Figure) \d+\.", tx):
            continue
        for m in re.finditer(r"(?<![A-Za-z])(?:Fig\.|Figs\.|Figura|Figure)\s(\d+)", tx):
            n = int(m.group(1))
            if n not in vistos:
                vistos.append(n)
    return vistos


for idi in ("es", "en"):
    ent = getattr(A, idi) or f"{CARP[idi]}/SRL_maqueta_2col_{idi}_v23.docx"
    if not os.path.exists(ent):
        print(f"❌ no existe {ent}"); continue
    print(f"\n== {idi.upper()} · {ent}")
    doc = docx.Document(ent)
    ps = todos_los_parrafos(doc)
    for a, b in TXT[idi]:
        k = reemplazar_en(ps, a, b)
        if k == 0 and not a.startswith(("Flores-Riera¹ *", "Façade", "façade")):
            print(f"   [!] NO ENCONTRADO: {a[:80]}")
        elif k:
            print(f"   ✓ {a[:50]}… ({k})")
    figura3(doc, idi)
    print(f"   números de figura 5 ↔ 6 intercambiados: {intercambiar_5_6(doc)}")
    print(f"   orden de primera cita: {primera_cita(doc)}")
    sal = ent.replace("_v23.docx", "_v24.docx")
    doc.save(sal)
    print(f"✅ {sal}")
