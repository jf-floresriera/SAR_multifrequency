# Figuras y tablas del artículo / Article figures and tables

🇪🇸 Qué produce cada figura y tabla. El paso `paquete` las copia a `06_articulo/` con la numeración del artículo, en español e inglés (`_es`, `_en`) y en pdf, eps, tiff y png.
🇬🇧 What produces each figure and table. The `paquete` step copies them to `06_articulo/` with the article numbering, in Spanish and English and in pdf, eps, tiff and png.

## Texto principal / Main text
| # | Contenido / Content | Paso / Step | Archivo en `06_articulo/` |
|---|---|---|---|
| Fig. 1 | Ubicación, fallas activas (GEM) y epicentros (USGS) / Location, faults and epicenters | `mapas_base` | `figuras/Fig01_ubicacion` |
| Fig. 2 | Huellas de los datos y geometría de adquisición / Data footprints and geometry | `cobertura` | `figuras/Fig02_datos_cobertura` |
| Fig. 3 | Flujo de trabajo por pregunta / Workflow by research question | `docs/hacer_flujo_carriles.py` | `figuras/Fig03_flujo_trabajo` |
| Fig. 4 | Desplazamiento LOS, C vs L / LOS displacement | `comparacion` | `figuras/Fig04_LOS_C_vs_L` |
| Fig. 5 | Perfil N–S a 66,95° O / N–S profile at 66.95° W | `insar_metricas` | `figuras/Fig05_perfil` |
| Fig. 6 | Componentes Este y Vertical, C vs L / East and Up components | `descomp` | `figuras/Fig06_este_vertical` |
| Fig. 7 | Coherencia por banda y cobertura / Coherence by band and land cover | `cobertura_coh` | `figuras/Fig07_coherencia_cobertura` |
| Fig. 8 | Pérdida de coherencia (ΔCOH) y daño / Coherence loss and damage | `danio_coh` | `figuras/Fig08_perdida_coherencia` |
| Fig. 9 | Banda X: óptico, Umbra co-registrado e índices / X-band | `banda_x` | `figuras/Fig09_banda_X_compuesta` |
| Fig. 10 | Daño vs deformación y distancia a la falla / Damage vs deformation | `danio_deform` | `figuras/Fig10_danio_deformacion` |
| Tabla 1 | Datos SAR y ópticos / SAR and optical data | `tablas` | `tablas/Tabla1_datos` |
| Tabla 2 | Procesamiento y referencia / Processing and referencing | `tablas` | `tablas/Tabla2_procesamiento` |
| Tabla 3 | Detección de daño por banda / Damage detection by band | `tabla3` | `tablas/Tabla3_deteccion_danio` |

## Material suplementario / Supplementary material
| # | Contenido / Content | Paso / Step |
|---|---|---|
| Fig. S1–S2 | LOS de los productos de UCSD (región y costa) / UCSD LOS | `insar_metricas` |
| Fig. S3–S5 | Franjas, LOS y perfil con UCSD / Fringes, LOS and profile with UCSD | `comparacion`, `insar_metricas` |
| Fig. S6 | Mosaicos NISAR / NISAR mosaics | `mosaico` |
| Fig. S7 | Cronología de adquisiciones / Acquisition timeline | `inventario` |
| Fig. S8–S9 | Ventanas S1–S5 de banda X (crudo y clases) / X-band windows | `banda_x` |
| Fig. S10 | Todos los índices X / All X-band indices | `banda_x` |
| Fig. S11 | Prueba de la regresión fase–altura / Phase–elevation regression test | `tropo` |
| Tabla S1 | Calidad por producto / Per-product quality | `tablas` |
| Tabla S2 | Costuras de los mosaicos / Mosaic seams | `tablas` |
| Tabla S3 | C vs L y propios vs UCSD (con y sin troposfera) / C vs L and own vs UCSD | `tablas` |
| Tabla S4 | ΔCOH por pasada / ΔCOH per track | `danio_coh` |
| Tabla S5–S7 | Índices X, co-registro y sensibilidad / X indices, co-registration, sensitivity | `banda_x` |
| Tabla S8–S9 | Daño por distancia y regresiones logísticas / Damage by distance, logistic models | `danio_deform` |
| Tabla S10–S11 | Troposfera: sin corrección, fase–altura y GACOS / Troposphere comparison | `tropo_tabla` |
| Texto S1 | Corrección troposférica / Tropospheric correction | — |
