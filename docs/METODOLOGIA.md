# Metodología / Methodology

🇪🇸 Resumen del método del artículo y del paso del cuaderno maestro (`notebooks/00_Maestro.ipynb`) que lo ejecuta. Cada paso se corre con `P("id")`; el script está en `src/` (lista completa en [`SCRIPTS.md`](SCRIPTS.md)).
🇬🇧 Summary of the article's method and of the master-notebook step that runs it. Each step runs with `P("id")`; scripts are in `src/` (full list in [`SCRIPTS.md`](SCRIPTS.md)). English version below.

## Preguntas / Research questions
1. ¿Cuánto difieren las bandas C y L al medir el desplazamiento cosísmico y por qué?
2. ¿Qué banda y qué observable detectan mejor el daño urbano?
3. ¿El daño a escala de edificio se relaciona con la deformación InSAR o con la distancia a la falla?

## 1. Datos / Data
| Banda | Sensor | Productos | Paso |
|---|---|---|---|
| C (5,55 cm) | Sentinel-1 | HyP3 INSAR_GAMMA: 033A y 025D cosísmicos (18→25 jun) y pares presísmicos | `inv_s1`, `hyp3_envio`, `hyp3_estado`, `s1_tif`, `presismico` |
| L (23,8 cm) | NISAR | GUNW 162A, 061A (asc.), 126D, 054D (desc.) y pares presísmicos | `inv_nisar`, `descargas`, `nisar_tif` |
| L | ALOS-2 y NISAR (UCSD/Scripps) | LOS publicado, solo comparación externa | `ucsd_los` |
| X | Umbra | GEC 30 jun (48°, mirada izquierda) y 2 jul (27°, mirada derecha) | `inv_umbra`, `descargas` |
| Óptico | Vantor (0,35 m) | 21 mar (antes) y 29 jun (después) | `vantor`, `descargar_opticos.py` |
| Daño | HOTOSM + Copernicus EMS (EMSR884) | clase por edificio: destruido, dañado, sin daño | `danio_ref` |
| Troposfera | GACOS | ZTD por fecha y hora de paso | `gacos_descarga`, `gacos` |
| Cobertura | ESA WorldCover 2021 | 10 m | `cobertura_coh` |

## 2. Armonización InSAR / InSAR harmonization (`nisar_tif`, `s1_tif`, `mosaico`, `qc`)
- LOS en mm, + = hacia el satélite; grilla común 0,0008° (≈ 88 m); coherencia ≥ 0,3; solo tierra (`mascaras.py`).
- Referencia: se resta la mediana del LOS en píxeles a > 20 km de las fallas activas (GEM); con < 500 píxeles el producto no se refiere.
- Ionosfera (NISAR): se resta la pantalla de división espectral del GUNW (`*_los_iono_m.tif`; comprobación en `verif_iono`).
- Troposfera: **GACOS** (adoptada): ΔZTD = ZTD(sec) − ZTD(ref), remuestreado a la grilla y sumado al LOS como ΔZTD / cos θ (`gacos` → `*_los_gacos_m.tif`). Se comparó con ninguna corrección y con una regresión fase–altura (Doin et al., 2009; `tropo` → `*_los_tropo_m.tif`), descartada porque absorbe deformación (Tablas S10–S11, Fig. S11). El interruptor `CORR_TROPO` de la celda 0 elige la versión (`src/troposfera_modo.py`).
- Borde de NISAR 162A F007: franja de ~8 km con fase mal desenvuelta, recortada 10 km (`nisar_borde`).
- Mosaicos por familia y dirección, igualando el desfase con la mediana del solape; un mosaico se muestra solo si la MAD de la costura es ≤ 40 mm (`mosaico`, `comparacion`).

## 3. Desplazamiento C vs L / C vs L displacement (`comparacion`, `insar_metricas`, `descomp`)
- Mapas LOS con la misma ventana y escala (±400 mm), perfil N–S a 66,95° O (Fig. 5).
- Este y Vertical por mínimos cuadrados con un producto ascendente y uno descendente, Norte = 0 (Wright et al., 2004); L − C en píxeles comunes sobre tierra: sesgo, RMSE, MAD, R², pendiente (Fig. 6, Tablas S3 y S11).
- Comparación de nuestros NISAR con los de UCSD, con y sin troposfera (Tabla S3).

## 4. Coherencia por cobertura / Coherence by land cover (`cobertura_coh`)
WorldCover remuestreado a la grilla común (moda); coherencia cosísmica completa por clase y banda; δ de Cliff entre bandas y Kruskal–Wallis entre clases (Fig. 7).

## 5. Daño por pérdida de coherencia / Coherence-loss damage (`danio_coh`)
ΔCOH = coh_pre − coh_co (misma geometría), muestreado por edificio; Kruskal–Wallis, δ de Cliff con IC 95 % por bootstrap y AUC = (δ + 1)/2 (Fig. 8, Tabla 3, Tabla S4).

## 6. Banda X / X-band (`alinear_local.py` en PC, `banda_x`)
Co-registro manual Umbra–óptico en cinco ventanas (S1–S4 urbanas de 700 m y S5 de 1100 m en el aeropuerto), verificado con información mutua normalizada; error residual por correlación de bordes (Tabla S6; método en [`ALINEACION_LOCAL.md`](ALINEACION_LOCAL.md)). Índices por edificio (buffer de 10 m, filtro de Lee ≈ 2,5 m): retrodispersión media y p90, CV local, fracciones brillante y de sombra, cuatro texturas GLCM; Kruskal–Wallis, ε², Holm y δ de Cliff; sensibilidad sin co-registro (Fig. 9, Tablas 3, S5–S7).

## 7. Daño vs deformación / Damage vs deformation (`danio_deform`)
Distancia a la falla activa más cercana y magnitud del gradiente horizontal del LOS (suavizado gaussiano σ = 1,5 píxeles; mediana entre pasadas de la misma banda). Regresiones logísticas con AUC por validación cruzada espacial en bloques de 2 km (cinco pliegues) (Fig. 10, Tablas S8–S9).

## 8. Salida / Output (`tablas`, `tabla3`, `tropo_tabla`, `paquete`)
Tablas 1–3 y S1–S11, y el paquete `06_articulo/` con las Figs. 1–10 y el material suplementario en español e inglés (pdf, eps, tiff y png). Lista: [`LISTA_FIGURAS.md`](LISTA_FIGURAS.md).

---

# 🇬🇧 English version

1. **Data:** Sentinel-1 (C-band, HyP3), NISAR (L-band GUNW), UCSD/Scripps LOS (external comparison), Umbra (X-band GEC), Vantor optical, HOTOSM + Copernicus EMS damage, GACOS troposphere, ESA WorldCover.
2. **InSAR harmonization:** LOS in mm (+ toward satellite) on a 0.0008° grid, coherence ≥ 0.3, land only; far-field reference (> 20 km from GEM faults; ≥ 500 pixels); NISAR split-spectrum ionosphere; **GACOS troposphere adopted** (ΔZTD / cos θ), compared with no correction and with a phase–elevation regression that was rejected because it absorbs deformation (`CORR_TROPO` in cell 0); NISAR 162A edge trimmed; mosaics shown only if the seam MAD ≤ 40 mm.
3. **C vs L displacement:** common-scale LOS maps, 66.95° W profile (Fig. 5), East/Up by least squares with North = 0 and L − C statistics (Fig. 6, Tables S3, S11), own NISAR vs UCSD with and without troposphere.
4. **Coherence by land cover:** WorldCover on the common grid; Cliff's δ and Kruskal–Wallis (Fig. 7).
5. **Coherence-loss damage:** ΔCOH = coh_pre − coh_co per building; Kruskal–Wallis, Cliff's δ with bootstrap CI, AUC = (δ + 1)/2 (Fig. 8, Table 3).
6. **X-band:** manual Umbra–optical co-registration in five windows (residual error in Table S6), building-level indices and statistics, sensitivity without co-registration (Fig. 9, Tables 3, S5–S7).
7. **Damage vs deformation:** fault distance and horizontal LOS gradient; logistic regressions with 2 km spatial-block cross-validated AUC (Fig. 10, Tables S8–S9).
8. **Output:** Tables 1–3 and S1–S11 and the `06_articulo/` package (Figs. 1–10 and supplement, Spanish and English).
