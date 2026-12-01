# -*- coding: utf-8 -*-
"""
TABLA 3 DEL ARTÍCULO: DETECCIÓN DE DAÑO POR BANDA (C, L y X) / Table 3: damage detection by band
==================================================================================================
Une en una sola tabla comparable:
  · bandas C y L: pérdida de coherencia ΔCOH = coh pre − coh co por edificio (03_resultados/coherencia/tabla4_dcoh_es.csv, paso danio_coh);
  · banda X: los 2 mejores índices por escena Umbra, ALINEADOS (03_resultados/banda_x/tabla3_banda_x_es.csv, paso banda_x).
Medidas: δ de Cliff destruido vs sin daño (IC 95 %) y dañado/destruido vs sin daño; AUC de separación = max(AUC, 1 − AUC) para
que todas las métricas se lean igual (0,5 = no separa, 1 = separa perfecto), con el sentido del efecto aparte.
Salidas: 05_documentacion/tablas/Tabla3_deteccion_danio_{es,en}.{csv,md}
"""
import os
import numpy as np
import pandas as pd

RAIZ = globals().get("RAIZ", "/content/drive/My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR")
OUT = f"{RAIZ}/05_documentacion/tablas"; os.makedirs(OUT, exist_ok=True)
N_X = int(globals().get("N_MEJORES_X", 2))

filas = []
coh = pd.read_csv(f"{RAIZ}/03_resultados/coherencia/tabla4_dcoh_es.csv")
for _, r in coh.iterrows():
    filas.append(dict(banda=r.banda, sensor=f"{r.sensor} {r.geometria}", metrica="ΔCOH (coh pre − coh co)", metric="ΔCOH (pre − co coherence)",
                      n_destruido=int(r.n_destruido), n_danado=int(r.n_danado), n_sin_dano=int(r.n_sin_dano),
                      delta_destruido=r.delta_destruido_vs_sin, ic95_destruido=r.ic95_dest,
                      delta_danado_o_destruido=r.delta_danado_o_destruido_vs_sin, p_kruskal=r.p))
x = pd.read_csv(f"{RAIZ}/03_resultados/banda_x/tabla3_banda_x_es.csv")
x = x[x.alineacion == "alineado"].copy()
INDICES_EN = {"σ medio (dB)": "mean σ (dB)", "σ p90 (dB)": "σ p90 (dB)", "CV local": "local CV", "fracción brillante": "bright fraction",
              "fracción de sombra": "shadow fraction", "GLCM entropía": "GLCM entropy", "GLCM contraste": "GLCM contrast",
              "GLCM homogeneidad": "GLCM homogeneity", "GLCM disimilitud": "GLCM dissimilarity"}
UMB = {"umbra1": "Umbra 48° izq. (30-jun)", "umbra2": "Umbra 27° der. (2-jul)"}
UMB_EN = {"umbra1": "Umbra 48° left (30 Jun)", "umbra2": "Umbra 27° right (2 Jul)"}
for u, g in x.groupby("umbra"):
    g = g.reindex(g.delta_destruido_vs_sin.abs().sort_values(ascending=False).index).head(N_X)
    for _, r in g.iterrows():
        filas.append(dict(banda="X", sensor=UMB[u], sensor_en=UMB_EN[u], metrica=r.indice, metric=INDICES_EN.get(r.indice, r.indice),
                          n_destruido=int(r.n_destruido), n_danado=int(r.n_danado), n_sin_dano=int(r.n_sin_dano),
                          delta_destruido=r.delta_destruido_vs_sin, ic95_destruido=r.ic95_dest,
                          delta_danado_o_destruido=r.delta_danado_vs_sin, p_kruskal=r.p_holm))
T = pd.DataFrame(filas)
T["auc_separacion"] = 0.5 + T.delta_destruido.abs() / 2                 # AUC = (δ + 1)/2 → max(AUC, 1 − AUC)
T["sentido"] = np.where(T.delta_destruido > 0, "mayor en destruidos", "menor en destruidos")
T["sentido_en"] = np.where(T.delta_destruido > 0, "higher in destroyed", "lower in destroyed")
T["sensor_en"] = T.get("sensor_en", pd.Series(dtype=str)).fillna(T.sensor)
T = T.sort_values(["banda", "auc_separacion"], ascending=[True, False])

es = T[["banda", "sensor", "metrica", "n_destruido", "n_danado", "n_sin_dano", "delta_destruido", "ic95_destruido", "auc_separacion",
        "sentido", "delta_danado_o_destruido", "p_kruskal"]].round(3)
en = T[["banda", "sensor_en", "metric", "n_destruido", "n_danado", "n_sin_dano", "delta_destruido", "ic95_destruido", "auc_separacion",
        "sentido_en", "delta_danado_o_destruido", "p_kruskal"]].round(3)
en.columns = ["band", "sensor", "metric", "n_destroyed", "n_damaged", "n_undamaged", "delta_destroyed", "ci95_destroyed", "auc_separation",
              "direction", "delta_damaged_or_destroyed", "p"]
es.columns = ["Banda", "Sensor / geometría", "Métrica", "n destruido", "n dañado", "n sin daño", "δ destruido vs sin daño", "IC 95 %",
              "AUC de separación", "Sentido", "δ dañado/destruido vs sin daño", "p"]
for idi, d in (("es", es), ("en", en)):
    d.to_csv(f"{OUT}/Tabla3_deteccion_danio_{idi}.csv", index=False)
    open(f"{OUT}/Tabla3_deteccion_danio_{idi}.md", "w", encoding="utf-8").write(d.to_markdown(index=False))
print(es.to_string(index=False))
print(f"\nTabla 3 → {OUT}/Tabla3_deteccion_danio_es|en.csv/.md")
