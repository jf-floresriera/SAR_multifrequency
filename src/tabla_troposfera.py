# -*- coding: utf-8 -*-
"""
Tablas S10 y S11: sin corrección troposférica vs regresión fase–altura vs GACOS
================================================================================
Tables S10 and S11: no tropospheric correction vs phase–elevation regression vs GACOS.

Entradas / inputs (02_procesados/):
  troposfera/troposfera_validacion_es.csv   (paso `tropo`: RMS con validación cruzada en damero de 10 km, porque se AJUSTA a los datos)
  troposfera/gacos_validacion_es.csv        (paso `gacos`: RMS en todo el campo lejano; GACOS no usa el interferograma)
  descomposicion_sin_tropo/, descomposicion_tropo/, descomposicion/  → comparacion_C_vs_L_es.csv (C vs L, Este y Vertical)
Salidas / outputs: troposfera/tabla_troposfera_productos_{es,en}.csv (S10) y tabla_troposfera_C_vs_L_{es,en}.csv (S11)
"""
import os

import numpy as np
import pandas as pd

RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
T = f"{RAIZ}/02_procesados/troposfera"
os.makedirs(T, exist_ok=True)

# ---- S10: por producto / per product -------------------------------------------------------------------------------
G = pd.read_csv(f"{T}/gacos_validacion_es.csv")
E = pd.read_csv(f"{T}/troposfera_validacion_es.csv") if os.path.exists(f"{T}/troposfera_validacion_es.csv") else pd.DataFrame(columns=["producto"])
E = E.set_index("producto")
filas = []
for _, g in G.iterrows():
    e = E.loc[g.producto] if g.producto in E.index else None
    emp_ok = e is not None and bool(e.get("aplicada", False))
    filas.append({
        "sensor": g.sensor, "producto": g.producto, "pasada": g.pasada,
        "pix_campo_lejano": int(g.pix_campo_lejano) if pd.notna(g.get("pix_campo_lejano")) else 0,
        "rms_sin_correccion_mm": g.rms_campo_lejano_antes_mm,
        "empirica_k_mm_por_km": e["k_mm_por_km"] if emp_ok else np.nan,
        "empirica_cambio_rms_validacion_cruzada_pct": -e["reduccion_rms_pct"] if emp_ok and pd.notna(e.get("reduccion_rms_pct")) else np.nan,
        "empirica_cambio_perfil_mm": e["cambio_a_lo_largo_perfil_mm"] if emp_ok else np.nan,
        "empirica_nota": "" if emp_ok else (str(e["motivo"]) if e is not None and pd.notna(e.get("motivo")) else "no ajustable"),
        "gacos_rms_mm": g.rms_campo_lejano_despues_mm,
        "gacos_cambio_rms_pct": -g.reduccion_rms_pct if pd.notna(g.get("reduccion_rms_pct")) else np.nan,
        "gacos_rms_signo_opuesto_mm": g.rms_con_signo_opuesto_mm,
        "gacos_cambio_perfil_mm": g.cambio_a_lo_largo_perfil_mm,
    })
S10 = pd.DataFrame(filas)
v = S10.dropna(subset=["rms_sin_correccion_mm", "gacos_rms_mm"])
v = v[v.pix_campo_lejano > 0]
if len(v):
    w = v.pix_campo_lejano.astype(float)
    antes = float(np.sqrt((w * v.rms_sin_correccion_mm ** 2).sum() / w.sum()))
    despues = float(np.sqrt((w * v.gacos_rms_mm ** 2).sum() / w.sum()))
    S10 = pd.concat([S10, pd.DataFrame([{
        "sensor": "Todos (agrupado por píxeles)", "producto": "", "pasada": "", "pix_campo_lejano": int(w.sum()),
        "rms_sin_correccion_mm": round(antes, 1), "gacos_rms_mm": round(despues, 1),
        "gacos_cambio_rms_pct": round(100 * (despues / antes - 1), 1)}])], ignore_index=True)
S10.to_csv(f"{T}/tabla_troposfera_productos_es.csv", index=False)
S10.replace({"Todos (agrupado por píxeles)": "All (pixel-weighted)", "no ajustable": "not fittable"}).rename(columns={
    "producto": "product", "pasada": "track", "pix_campo_lejano": "far_field_pixels", "rms_sin_correccion_mm": "rms_uncorrected_mm",
    "empirica_k_mm_por_km": "empirical_k_mm_per_km", "empirica_cambio_rms_validacion_cruzada_pct": "empirical_rms_change_crossval_pct",
    "empirica_cambio_perfil_mm": "empirical_profile_change_mm", "empirica_nota": "empirical_note", "gacos_rms_mm": "gacos_rms_mm",
    "gacos_cambio_rms_pct": "gacos_rms_change_pct", "gacos_rms_signo_opuesto_mm": "gacos_rms_opposite_sign_mm",
    "gacos_cambio_perfil_mm": "gacos_profile_change_mm"}).to_csv(f"{T}/tabla_troposfera_productos_en.csv", index=False)

# ---- S11: acuerdo C vs L / C vs L agreement ------------------------------------------------------------------------
VAR = [("Sin corrección", "No correction", "_sin_tropo"), ("Regresión fase–altura", "Phase–elevation regression", "_tropo"),
       ("GACOS (adoptada)", "GACOS (adopted)", "")]
bloques = []
for es, en, suf in VAR:
    f = f"{RAIZ}/02_procesados/descomposicion{suf}/comparacion_C_vs_L_es.csv"
    if not os.path.exists(f):
        print(f"[!] falta / missing {f} (corra la celda C1h)")
        continue
    c = pd.read_csv(f)
    c.insert(0, "correccion", es); c.insert(1, "_en", en)
    bloques.append(c)
if bloques:
    S11 = pd.concat(bloques, ignore_index=True)
    cols = ["correccion", "componente", "n_comun", "r2", "pendiente", "sesgo_L_menos_C_mm", "rmse_mm", "mad_mm"]
    S11_es = S11[[c for c in cols if c in S11.columns]]
    S11_es.to_csv(f"{T}/tabla_troposfera_C_vs_L_es.csv", index=False)
    S11_en = S11.assign(correccion=S11["_en"]).replace({"Este": "East", "Vertical": "Up"})[[c for c in cols if c in S11.columns]]
    S11_en.rename(columns={"correccion": "correction", "componente": "component", "n_comun": "n_common", "pendiente": "slope",
                           "sesgo_L_menos_C_mm": "bias_L_minus_C_mm"}).to_csv(f"{T}/tabla_troposfera_C_vs_L_en.csv", index=False)
    print("\n=== Tabla S11 · C vs L ===")
    print(S11_es.to_string(index=False))
print("\n=== Tabla S10 · por producto / per product ===")
print(S10.to_string(index=False))
