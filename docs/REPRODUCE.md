<p align="right"><b>🇬🇧 English</b> · <a href="#-reproducir-el-artículo-desde-cero">🇪🇸 Español</a></p>

# ▶️ Reproduce the article from scratch

Everything in the article (Figs. 1–10, Tables 1–3, supplement Figs. S1–S11, Tables S1–S11 and Text S1, and the Word files) comes out of one
notebook, [`notebooks/00_Maestro.ipynb`](../notebooks/00_Maestro.ipynb), run in Google Colab with the results saved to your Google Drive.
All input data are open. You do not need the author's computer or Drive.

## 1. What you need

| | |
|---|---|
| Google account | Colab (free tier works; a session with more RAM helps in section C) and Google Drive with about **75 GB** free (author's run: NISAR 20 GB, Sentinel-1 16 GB, Umbra 21 GB, work folder 8 GB, the rest < 10 GB). The optional full optical download in D5 is **not** needed for the article and adds ~255 GB (Vantor 219 GB, Planet 35 GB) |
| NASA Earthdata account (free) | https://urs.earthdata.nasa.gov — used for ASF search, NISAR downloads and HyP3 (Sentinel-1 processing) |
| HyP3 credits | Sentinel-1 interferograms are processed by ASF HyP3 with **your** account: 2 coseismic + 2 pre-event pairs (INSAR_GAMMA, 15 credits each), within the free monthly allowance |
| GACOS maps (free) | Zenith tropospheric delay maps from http://www.gacos.net for the troposphere correction (6 requests, see §3); they arrive by e-mail in minutes to hours |
| Time | Several hours in total, mostly waiting for HyP3 (~1 h) and downloads |

Store the Earthdata user and password in **Colab Secrets** (🔑 icon, left bar) as `EARTHDATA_USER` and `EARTHDATA_PASS`, with notebook access on.

## 2. Run the notebook

1. Open the notebook from GitHub in Colab: https://colab.research.google.com/github/jf-floresriera/SAR_multifrequency/blob/main/notebooks/00_Maestro.ipynb
2. **Cell 0** (always first): installs libraries, clones the code, mounts Drive and creates `My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR`.
   On a new Drive no step is marked as done, so every step runs.
3. Run the sections in order. Each step is a call `P("id")`; `forzar=True` repeats a step on purpose.

| Section | Steps (`P("id")`) | What it does | Needs |
|---|---|---|---|
| **A** Inventory | `inv_umbra`, `inv_nisar`, `inv_s1`, `inv_alos2`, `inv_tabla`, `mapas_base` | Finds every acquisition; base maps (Fig. 1) | Earthdata |
| **B** HyP3 and downloads | `hyp3_envio` (`confirmar=True`), `hyp3_estado`, `descargas` | Submits the Sentinel-1 pairs to HyP3 (only what does not exist), downloads NISAR, Umbra and the finished HyP3 products | Earthdata, HyP3 credits; wait until jobs are `SUCCEEDED` |
| **C** InSAR C and L | `auxiliares`, `nisar_tif`, `s1_tif`, `presismico` (`confirmar=True` sends the pre-event S-1 pairs), `auditoria`, `verif_iono`, `nisar_borde`, `ucsd_los`, `mosaico`, `descomp`; troposphere: C1f `tropo` (test, not adopted), C1g-0 `gacos_descarga`, C1g `gacos`, C1h (re-runs `mosaico`, `comparacion`, `insar_metricas`, `danio_deform`, `tablas`, `tropo_tabla`, `paquete` with GACOS); then `qc`, `comparacion`, `insar_metricas`, `tablas`, `inventario`, `cobertura` | GeoTIFFs, ionosphere, NISAR edge trim, UCSD products, mosaics, troposphere (GACOS), East/Up, Figs. 2–6, Tables 1–2, S1–S3 and S10–S11, Fig. S11 | GACOS maps in Drive (§3) |
| **D** Damage | `danio_ref`, D1a (`banda_x`), `danio_coh` | Reference damage (HOTOSM + Copernicus EMS), X-band (Fig. 9, plates, Table S5–S7), coherence loss (Fig. 8) | see notes below |
| **E** Final outputs | E1 (re-make with the final color maps), E2: `cobertura_coh`, `danio_deform`, `tabla3`, `paquete`; E3: Word | Figs. 7 and 10, Table 3, the `06_articulo/` package and the Word files | — |

Appendix **F** (review tools and history) is **not** needed.

## 3. Notes on specific steps

- **X-band alignment (D1a).** The Umbra ↔ optical offsets were measured by hand on a PC (`src/alinear_local.py ajustar`). They are stored
  in the repository, [`config/alineacion_manual_local.json`](../config/alineacion_manual_local.json), and D1a copies them to your Drive if
  they are not there, so Fig. 9 is reproduced exactly. To redo the alignment yourself, see [`docs/ALINEACION_LOCAL.md`](ALINEACION_LOCAL.md).
- **Copernicus EMS (`danio_ref`).** If the automatic download of activation EMSR884 fails, download the vector package from
  https://mapping.emergency.copernicus.eu/activations/EMSR884/download/ and unzip it into `GUAIRA-SAR/01_datos_crudos/danio_referencia/cems/`;
  then repeat `P("danio_ref", forzar=True)`.
- **Vantor and Planet imagery** (CC BY-NC 4.0) are read from their public open-data buckets; they are not redistributed in this repository.
- **RAM.** If Colab runs out of memory, restart the session, run cell 0 and repeat only the missing step (C1h is the heaviest cell).
- **Troposphere (GACOS).** Cell 0 sets `CORR_TROPO = "gacos"`, so every InSAR step uses the GACOS-corrected LOS (`*_los_gacos_m.tif`);
  the tests write to separate folders and never overwrite the article (`"empirica"` → `descomposicion_tropo/`, `"ninguna"` →
  `descomposicion_sin_tropo/`; see `src/troposfera_modo.py`). GACOS links expire after 72 h, so you need **your own** maps: submit six
  requests at http://www.gacos.net (region lat 10.0–11.0, lon −68.3 to −66.1; format GeoTIFF; one request per overpass time, UTC):

  | Drive subfolder (`01_datos_crudos/gacos/…`) | Time (UTC) | Dates |
  |---|---|---|
  | `1_S1_025D` | 10:16 | 20260618, 20260625 |
  | `2_S1_033A` | 22:42 | 20260618, 20260625 |
  | `3_N061A` | 09:58 | 20260618, 20260630 |
  | `4_N162A` | 10:06 | 20260613, 20260625 |
  | `5_N126D` | 22:54 | 20260622, 20260704 |
  | `6_N054D` | 23:02 | 20260617, 20260629 |

  Paste each e-mailed link into the `ENLACES_GACOS` dictionary of cell **C1g-0** (or unpack the `.ztd.tif` files into those subfolders by
  hand). C1g-0 skips folders that already contain the maps. If the site's buttons do not respond (an outdated script library), use another
  browser or fill the form fields N, S, W, E directly.
- **Author's two-column layout (E3b).** `manuscrito/actualizar_maqueta_v23.py` updates the author's hand-edited layout
  (`07_articulo/{Español,English}/SRL_maqueta_2col_*_v22.docx`). It is not needed to reproduce the results; E3 builds the Word files from
  the repository text.

## 4. What you get

```text
GUAIRA-SAR/06_articulo/
├── figuras/        Fig01 … Fig10        (es / en · png, pdf, tiff, eps)
├── tablas/         Tabla1 … Tabla3      (es / en · csv, md)
├── suplementario/  FigS1 … FigS11, TablaS1 … TablaS11
├── manuscrito/     SRL_manuscrito_{es,en}.docx · SRL_suplemento_es.docx / SRL_supplement_en.docx · SRL_carta_editor_es.docx / SRL_cover_letter_en.docx · maqueta/SRL_maqueta_2col_{es,en}
└── INDICE_es.md / INDEX_en.md           (what each file is and where it comes from)
```

To check your run, compare Table 3 with the article: AUC of destroyed vs undamaged buildings 0.57–0.60 (C-band), 0.63–0.66 (L-band) and
0.67–0.70 (X-band, 27° scene); and Table S11: with GACOS, L − C agreement East R² 0.62 and Up R² 0.28 (no correction: 0.57 and 0.21).

## 5. Expected differences

- HyP3 may use a newer GAMMA version than in December 2026, which can change the Sentinel-1 products slightly.
- NISAR products are provisional and ASF may reprocess them; UCSD may update its rapid-response products.
- Bootstrap confidence intervals use random resampling and can change in the second decimal; Cliff's δ, ε², p-values and AUC do not.
- GACOS maps are computed from the ECMWF archive; a later request should give the same maps unless GACOS updates its model.

---

# ▶️ Reproducir el artículo desde cero

Todo el artículo (Figs. 1–10, Tablas 1–3, suplemento con Figs. S1–S11, Tablas S1–S11 y Texto S1, y los Word) sale de un solo cuaderno,
[`notebooks/00_Maestro.ipynb`](../notebooks/00_Maestro.ipynb), que corre en Google Colab y guarda los resultados en su Google Drive.
Todos los datos de entrada son abiertos. No hace falta la computadora ni el Drive del autor.

## 1. Qué necesita

| | |
|---|---|
| Cuenta de Google | Colab (sirve la versión gratuita; una sesión con más RAM ayuda en la sección C) y Google Drive con unos **75 GB** libres (corrida del autor: NISAR 20 GB, Sentinel-1 16 GB, Umbra 21 GB, carpeta de trabajo 8 GB, el resto < 10 GB). La descarga opcional del óptico completo en D5 **no** es necesaria para el artículo y suma ~255 GB (Vantor 219 GB, Planet 35 GB) |
| Cuenta NASA Earthdata (gratuita) | https://urs.earthdata.nasa.gov — para buscar en ASF, bajar NISAR y usar HyP3 (procesamiento de Sentinel-1) |
| Créditos de HyP3 | Los interferogramas de Sentinel-1 los procesa HyP3 de ASF con **su** cuenta: 2 pares cosísmicos + 2 previos (INSAR_GAMMA, 15 créditos cada uno), dentro de la cuota mensual gratuita |
| Mapas GACOS (gratuitos) | Mapas de retraso troposférico cenital de http://www.gacos.net para la corrección troposférica (6 solicitudes, ver §3); llegan por correo en minutos u horas |
| Tiempo | Varias horas en total, sobre todo esperando a HyP3 (~1 h) y las descargas |

Guarde el usuario y la clave de Earthdata en **Secretos de Colab** (ícono 🔑, barra izquierda) como `EARTHDATA_USER` y `EARTHDATA_PASS`, con acceso para el cuaderno.

## 2. Correr el cuaderno

1. Abra el cuaderno desde GitHub en Colab: https://colab.research.google.com/github/jf-floresriera/SAR_multifrequency/blob/main/notebooks/00_Maestro.ipynb
2. **Celda 0** (siempre primero): instala, clona el código, monta Drive y crea `My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR`.
   En un Drive nuevo ningún paso aparece como hecho, así que todos se ejecutan.
3. Corra las secciones en orden. Cada paso es `P("id")`; `forzar=True` repite un paso a propósito.

| Sección | Pasos (`P("id")`) | Qué hace | Necesita |
|---|---|---|---|
| **A** Inventario | `inv_umbra`, `inv_nisar`, `inv_s1`, `inv_alos2`, `inv_tabla`, `mapas_base` | Encuentra todas las adquisiciones; mapas base (Fig. 1) | Earthdata |
| **B** HyP3 y descargas | `hyp3_envio` (`confirmar=True`), `hyp3_estado`, `descargas` | Envía los pares Sentinel-1 a HyP3 (solo lo que no existe), baja NISAR, Umbra y los productos HyP3 terminados | Earthdata, créditos HyP3; esperar a que los trabajos digan `SUCCEEDED` |
| **C** InSAR C y L | `auxiliares`, `nisar_tif`, `s1_tif`, `presismico` (`confirmar=True` envía los pares S-1 previos), `auditoria`, `verif_iono`, `nisar_borde`, `ucsd_los`, `mosaico`, `descomp`; troposfera: C1f `tropo` (prueba, no adoptada), C1g-0 `gacos_descarga`, C1g `gacos`, C1h (repite `mosaico`, `comparacion`, `insar_metricas`, `danio_deform`, `tablas`, `tropo_tabla`, `paquete` con GACOS); después `qc`, `comparacion`, `insar_metricas`, `tablas`, `inventario`, `cobertura` | GeoTIFF, ionosfera, recorte del borde NISAR, productos UCSD, mosaicos, troposfera (GACOS), Este/Vertical, Figs. 2–6, Tablas 1–2, S1–S3 y S10–S11, Fig. S11 | Mapas GACOS en Drive (§3) |
| **D** Daño | `danio_ref`, D1a (`banda_x`), `danio_coh` | Daño de referencia (HOTOSM + Copernicus EMS), banda X (Fig. 9, láminas, Tablas S5–S7), pérdida de coherencia (Fig. 8) | ver notas abajo |
| **E** Salidas finales | E1 (rehacer con las paletas finales), E2: `cobertura_coh`, `danio_deform`, `tabla3`, `paquete`; E3: Word | Figs. 7 y 10, Tabla 3, el paquete `06_articulo/` y los Word | — |

El anexo **F** (herramientas de revisión e histórico) **no** es necesario.

## 3. Notas sobre pasos concretos

- **Alineación de la banda X (D1a).** Los desfases Umbra ↔ óptico se midieron a mano en una PC (`src/alinear_local.py ajustar`). Están en el
  repositorio, [`config/alineacion_manual_local.json`](../config/alineacion_manual_local.json), y D1a los copia a su Drive si no están, así
  que la Fig. 9 se reproduce exactamente. Para rehacer la alineación, vea [`docs/ALINEACION_LOCAL.md`](ALINEACION_LOCAL.md).
- **Copernicus EMS (`danio_ref`).** Si falla la descarga automática de la activación EMSR884, baje el paquete vectorial de
  https://mapping.emergency.copernicus.eu/activations/EMSR884/download/ y descomprímalo en `GUAIRA-SAR/01_datos_crudos/danio_referencia/cems/`;
  luego repita `P("danio_ref", forzar=True)`.
- **Imágenes Vantor y Planet** (CC BY-NC 4.0): se leen de sus repositorios abiertos; no se redistribuyen en este repositorio.
- **RAM.** Si Colab se queda sin memoria, reinicie la sesión, corra la celda 0 y repita solo el paso que faltó (C1h es la celda más pesada).
- **Troposfera (GACOS).** La celda 0 fija `CORR_TROPO = "gacos"`, así que todos los pasos de InSAR usan el LOS corregido con GACOS
  (`*_los_gacos_m.tif`); las pruebas escriben en carpetas aparte y nunca pisan el artículo (`"empirica"` → `descomposicion_tropo/`,
  `"ninguna"` → `descomposicion_sin_tropo/`; ver `src/troposfera_modo.py`). Los enlaces de GACOS caducan a las 72 h, así que necesita
  **sus propios** mapas: envíe seis solicitudes en http://www.gacos.net (región lat 10,0–11,0, lon −68,3 a −66,1; formato GeoTIFF; una por
  hora de paso, UTC):

  | Subcarpeta en Drive (`01_datos_crudos/gacos/…`) | Hora (UTC) | Fechas |
  |---|---|---|
  | `1_S1_025D` | 10:16 | 20260618, 20260625 |
  | `2_S1_033A` | 22:42 | 20260618, 20260625 |
  | `3_N061A` | 09:58 | 20260618, 20260630 |
  | `4_N162A` | 10:06 | 20260613, 20260625 |
  | `5_N126D` | 22:54 | 20260622, 20260704 |
  | `6_N054D` | 23:02 | 20260617, 20260629 |

  Pegue el enlace de cada correo en el diccionario `ENLACES_GACOS` de la celda **C1g-0** (o descomprima a mano los `.ztd.tif` en esas
  subcarpetas). C1g-0 se salta las carpetas que ya tienen los mapas. Si los botones del sitio no responden (usa una librería que ya no
  carga), use otro navegador o llene directamente los campos N, S, W y E del formulario.
- **Maqueta a dos columnas del autor (E3b).** `manuscrito/actualizar_maqueta_v23.py` actualiza la maqueta editada a mano por el autor
  (`07_articulo/{Español,English}/SRL_maqueta_2col_*_v22.docx`). No hace falta para reproducir los resultados; E3 arma los Word desde el
  texto del repositorio.

## 4. Qué obtiene

```text
GUAIRA-SAR/06_articulo/
├── figuras/        Fig01 … Fig10        (es / en · png, pdf, tiff, eps)
├── tablas/         Tabla1 … Tabla3      (es / en · csv, md)
├── suplementario/  FigS1 … FigS11, TablaS1 … TablaS11
├── manuscrito/     SRL_manuscrito_{es,en}.docx · SRL_suplemento_es.docx / SRL_supplement_en.docx · SRL_carta_editor_es.docx / SRL_cover_letter_en.docx · maqueta/SRL_maqueta_2col_{es,en}
└── INDICE_es.md / INDEX_en.md           (qué es cada archivo y de dónde sale)
```

Para comprobar su corrida, compare la Tabla 3 con el artículo: AUC de destruidos frente a sin daño 0,57–0,60 (banda C), 0,63–0,66 (banda L)
y 0,67–0,70 (banda X, escena de 27°); y la Tabla S11: con GACOS, acuerdo L − C Este R² 0,62 y Vertical R² 0,28 (sin corrección: 0,57 y 0,21).

## 5. Diferencias esperables

- HyP3 puede usar una versión de GAMMA más nueva que la de diciembre de 2026, lo que puede cambiar levemente los productos Sentinel-1.
- Los productos NISAR son provisionales y ASF puede reprocesarlos; UCSD puede actualizar sus productos de respuesta rápida.
- Los intervalos de confianza por bootstrap usan remuestreo aleatorio y pueden cambiar en el segundo decimal; el δ de Cliff, ε², los valores p y el AUC no.
- Los mapas de GACOS se calculan con el archivo del ECMWF; una solicitud posterior debería dar los mismos mapas, salvo que GACOS actualice su modelo.
