# -*- coding: utf-8 -*-
"""
Maqueta v25 (ES y EN) a partir de la v24: revisión de par (coherencia interna) / Layout v25: peer-review pass
=============================================================================================================
1) Introducción: un párrafo nuevo sobre por qué comparar bandas exige armonizar (geometría, ionosfera, troposfera,
   geolocalización) y una frase sobre reproducibilidad (el texto principal queda < 6000 palabras).
2) Perfil (Fig. 5): Sentinel-1 ascendente no está referenciado, así que su nivel es arbitrario; la comparación se basa en
   la forma, y la curva de banda C es algo más empinada en el par que mira al este. Se suaviza «validación cruzada
   independiente» → «respalda» en Resultados, Discusión y Conclusiones, y se matiza la causa «la banda C subestima».
3) Métodos: la Tabla 2 incluye la troposfera. Datos y recursos: «DOI de Zenodo:».
Uso en Colab:  !python "{REPO}/manuscrito/actualizar_maqueta_v25.py" --raiz "{RAIZ}"
"""
import argparse
import copy
import os

import docx
from docx.oxml.ns import qn

ap = argparse.ArgumentParser()
ap.add_argument("--raiz", default="/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
ap.add_argument("--es", default=None)
ap.add_argument("--en", default=None)
A = ap.parse_args()
CARP = {"es": f"{A.raiz}/07_articulo/Español", "en": f"{A.raiz}/07_articulo/English"}
XS = "{http://www.w3.org/XML/1998/namespace}space"


def texto(p):
    return "".join(t.text or "" for t in p.iter(qn("w:t")))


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


def poner_texto(p, txt):
    rs = p.findall(qn("w:r"))
    for r_ in rs[1:]:
        p.remove(r_)
    for t in rs[0].findall(qn("w:t"))[1:]:
        rs[0].remove(t)
    t = rs[0].find(qn("w:t")); t.text = txt; t.set(XS, "preserve")


def parrafo_que_empieza(doc, inicio):
    for p in doc.element.body.iter(qn("w:p")):
        if texto(p).startswith(inicio):
            return p
    return None


INTRO = {
    "es": ("La longitud de onda condiciona lo que cada sensor puede registrar.",
           "Comparar bandas no es inmediato, porque cada sensor observa el mismo movimiento del terreno a través de un filtro distinto. La geometría de la línea de vista cambia con la dirección de la órbita y el lado de mirada, de modo que un mismo movimiento horizontal puede aparecer con signos opuestos (Wright et al., 2004). Los retrasos atmosféricos también difieren: el ionosférico crece con la longitud de onda y domina en banda L (Gomba et al., 2016), mientras que el troposférico es igual en todas las bandas y suele corregirse con modelos meteorológicos (Yu et al., 2018), porque las correcciones empíricas fase–altura pueden absorber deformación donde el relieve y las fallas están alineados (Doin et al., 2009). Además, los errores de geolocalización, que importan incluso en las bandas C y L (Yunjun et al., 2022), pueden superar el tamaño de un edificio en imágenes de muy alta resolución sin corrección del terreno. Una comparación justa exige, por tanto, armonizar los productos (grilla, referencia y correcciones atmosféricas) antes de atribuir cualquier diferencia a la longitud de onda."),
    "en": ("Wavelength determines what each sensor can record.",
           "Comparing bands is not straightforward, because each sensor observes the same ground motion through a different filter. The line-of-sight geometry changes with orbit direction and look side, so the same horizontal motion can appear with opposite signs (Wright et al., 2004). Atmospheric delays also differ: the ionospheric delay increases with wavelength and dominates in L-band (Gomba et al., 2016), whereas the tropospheric delay is the same in all bands and is usually corrected with weather models (Yu et al., 2018), because empirical phase–elevation corrections can absorb deformation where relief and faults are aligned (Doin et al., 2009). In addition, geolocation errors, which matter even for C- and L-band (Yunjun et al., 2022), can exceed the size of a building in very high resolution images without terrain correction. A fair comparison therefore requires harmonizing the products (grid, reference, and atmospheric corrections) before attributing any difference to wavelength."),
}

TXT = {"es": [
    ("y que, dentro de la franja costera, la deformación no explica qué edificios se dañaron.",
     "y que, dentro de la franja costera, la deformación no explica qué edificios se dañaron. Todo el procesamiento es reproducible con datos y código abiertos (ver Datos y recursos)."),
    ("La Tabla 2 resume el desfase de referencia, la corrección ionosférica y la coherencia de cada producto.",
     "La Tabla 2 resume el desfase de referencia, las correcciones ionosférica y troposférica y la coherencia de cada producto."),
    ("aumentan hacia la costa con la misma forma, de unos 40–140 mm en 10,40° N a unos 320–340 mm en 10,53° N, y la diferencia entre ambas se reduce de unos 100 mm en 10,40° N a casi cero entre 10,52° y 10,53° N. Como ambos sensores difieren en longitud de onda, órbita, lado de mirada y procesamiento, esta convergencia constituye una validación cruzada independiente. Sentinel-1 ascendente no tiene suficientes píxeles en el campo lejano para referirse (Tabla 2), por lo que la comparación se apoya sobre todo en la forma y el gradiente de las curvas, que no dependen de un desfase constante.",
     "aumentan hacia la costa de forma monótona, de unos 40–140 mm en 10,40° N a unos 320–340 mm en 10,53° N, donde coinciden; la curva de banda C es algo más empinada (unos 300 mm de aumento entre 10,40° y 10,53° N, frente a unos 190 mm en banda L). Sentinel-1 ascendente no tiene suficientes píxeles en el campo lejano para referirse (Tabla 2), así que el nivel de su curva es arbitrario y la comparación se apoya en la forma, que no depende de un desfase constante. Como ambos sensores difieren en longitud de onda, órbita, lado de mirada y procesamiento, esa forma común respalda que las dos bandas registran la misma señal."),
    ("El acuerdo en la forma, y la convergencia hacia la costa, entre Sentinel-1 ascendente y NISAR descendente en el perfil de la Figura 5 es la prueba más directa de que ambas bandas miden el mismo movimiento, porque los dos sensores difieren en longitud de onda, órbita, lado de mirada y procesamiento; como Sentinel-1 ascendente no pudo referirse al campo lejano (Tabla 2), la comparación no depende de un desfase constante.",
     "La forma común de Sentinel-1 ascendente y NISAR descendente en el perfil de la Figura 5, que aumentan hacia la costa y coinciden en 10,52–10,53° N, respalda que ambas bandas miden el mismo movimiento, porque los dos sensores difieren en longitud de onda, órbita, lado de mirada y procesamiento; como Sentinel-1 ascendente no pudo referirse al campo lejano (Tabla 2), esta comparación se basa en la forma y no en el nivel absoluto de las curvas."),
    ("justo cerca de la falla (Chen y Zebker, 2001). Los pares de NISAR",
     "justo cerca de la falla (Chen y Zebker, 2001), aunque en el par que mira hacia el este la curva de banda C es algo más empinada que la de banda L, por lo que esta causa explicaría solo parte de la diferencia. Los pares de NISAR"),
    ("y el acuerdo entre Sentinel-1 ascendente y NISAR descendente en el perfil costero constituye una validación cruzada independiente.",
     "y la forma común de Sentinel-1 ascendente y NISAR descendente en el perfil costero, dos sensores independientes, respalda que ambas bandas miden el mismo movimiento."),
    ("(DOI de Zenod: https://doi.org/10.5281/zenodo.24792900 )", "(DOI de Zenodo: https://doi.org/10.5281/zenodo.24792900)"),
], "en": [
    ("and that, within the coastal strip, deformation does not explain which buildings were damaged.",
     "and that, within the coastal strip, deformation does not explain which buildings were damaged. All processing is reproducible from open data and code (see Data and Resources)."),
    ("Table 2 summarizes the reference offset, ionospheric correction, and coherence of each product.",
     "Table 2 summarizes the reference offset, the ionospheric and tropospheric corrections, and the coherence of each product."),
    ("increase toward the coast with the same shape, from about 40–140 mm at 10.40° N to about 320–340 mm at 10.53° N, and the difference between them decreases from about 100 mm at 10.40° N to almost zero between 10.52° and 10.53° N. Because the two sensors differ in wavelength, orbit, look side, and processing, this convergence is an independent cross-validation. Ascending Sentinel-1 has too few far-field pixels to be referenced (Table 2), so the comparison relies mainly on the shape and gradient of the curves, which do not depend on a constant offset.",
     "increase monotonically toward the coast, from about 40–140 mm at 10.40° N to about 320–340 mm at 10.53° N, where they match; the C-band curve is somewhat steeper (an increase of about 300 mm between 10.40° and 10.53° N, versus about 190 mm in L-band). Ascending Sentinel-1 has too few far-field pixels to be referenced (Table 2), so the level of its curve is arbitrary and the comparison relies on the shape, which does not depend on a constant offset. Because the two sensors differ in wavelength, orbit, look side, and processing, this common shape supports that both bands record the same signal."),
    ("The agreement in shape, and the convergence toward the coast, between ascending Sentinel-1 and descending NISAR along the profile of Figure 5 is the most direct evidence that both bands measure the same motion, because the two sensors differ in wavelength, orbit, look side, and processing; because ascending Sentinel-1 could not be referenced to the far field (Table 2), the comparison does not depend on a constant offset.",
     "The common shape of ascending Sentinel-1 and descending NISAR along the profile of Figure 5, which increase toward the coast and match at 10.52–10.53° N, supports that both bands measure the same motion, because the two sensors differ in wavelength, orbit, look side, and processing; because ascending Sentinel-1 could not be referenced to the far field (Table 2), this comparison rests on the shape rather than on the absolute level of the curves."),
    ("right next to the fault (Chen and Zebker, 2001). The NISAR pairs",
     "right next to the fault (Chen and Zebker, 2001), although in the east-looking pair the C-band curve is somewhat steeper than the L-band one, so this cause would explain only part of the difference. The NISAR pairs"),
    ("and the agreement between ascending Sentinel-1 and descending NISAR along the coastal profile is an independent cross-validation.",
     "and the common shape of ascending Sentinel-1 and descending NISAR along the coastal profile, two independent sensors, supports that both bands measure the same motion."),
    ("(Zenodo DOIhttps://doi.org/10.5281/zenodo.24792900)", "(Zenodo DOI: https://doi.org/10.5281/zenodo.24792900)"),
]}


def palabras_texto_principal(doc, idi):
    ini, fin = ("INTRODUCCIÓN", "CONCLUSIONES") if idi == "es" else ("INTRODUCTION", "CONCLUSIONS")
    dentro, n, tras_fin = False, 0, False
    for el in doc.element.body:
        if el.tag != qn("w:p"):
            continue
        t = texto(el).strip()
        if t == ini:
            dentro = True; continue
        if t.startswith(("DATOS Y RECURSOS", "DATA AND RESOURCES")):
            break
        if dentro and t and not t.startswith(("Figura", "Figure", "Tabla", "Table")):
            n += len(t.split())
    return n


for idi in ("es", "en"):
    ent = getattr(A, idi) or f"{CARP[idi]}/SRL_maqueta_2col_{idi}_v24.docx"
    if not os.path.exists(ent):
        print(f"❌ no existe {ent}"); continue
    print(f"\n== {idi.upper()} · {ent}")
    doc = docx.Document(ent)
    ini, nuevo = INTRO[idi]
    p = parrafo_que_empieza(doc, ini)
    if p is None:
        print("   [!] no encontré el párrafo de la introducción")
    elif parrafo_que_empieza(doc, nuevo[:40]) is None:
        q = copy.deepcopy(p); poner_texto(q, nuevo); p.addnext(q); print("   ✓ párrafo nuevo en la introducción")
    for a, b in TXT[idi]:
        k = reemplazar(doc, a, b)
        print(f"   {'✓' if k else '[!] NO ENCONTRADO'} {a[:60]}…")
    print(f"   palabras del texto principal (Introducción → Conclusiones, sin pies): {palabras_texto_principal(doc, idi)}")
    sal = ent.replace("_v24.docx", "_v25.docx")
    doc.save(sal)
    print(f"✅ {sal}")
