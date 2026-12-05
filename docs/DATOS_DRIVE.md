# Estructura de datos en Google Drive / Data structure on Google Drive

🇪🇸 El cuaderno maestro trabaja sobre una carpeta de Google Drive, `My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR/`, que la celda 0 crea vacía. Los datos de entrada, los productos intermedios y los resultados **no están en GitHub ni en Zenodo** por su tamaño; todos se regeneran desde datos abiertos con el cuaderno (ver [`REPRODUCE.md`](REPRODUCE.md)). La carpeta del autor, con todos los productos ya calculados, **está disponible por solicitud** al autor de correspondencia (Jesús Enrique Flores-Riera, jfloresr@unal.edu.co); también se puede pedir desde el enlace de la carpeta con *Solicitar acceso*.

🇬🇧 The master notebook works on a Google Drive folder, `My Drive/InSAR_LaGuaira_Resultados/GUAIRA-SAR/`, which cell 0 creates empty. Input data, intermediate products and results are **not on GitHub or Zenodo** because of their size; all of them are regenerated from open data with the notebook (see [`REPRODUCE.md`](REPRODUCE.md)). The author's folder, with every product already computed, **is available on request** from the corresponding author (Jesús Enrique Flores-Riera, jfloresr@unal.edu.co); it can also be requested from the folder link with *Request access*.

📁 <https://drive.google.com/drive/folders/1qtUlaHGB8_O0BUFPDRS8Tqaao61fjExb>

## Estructura / Structure

```text
GUAIRA-SAR/
├── 01_datos_crudos/          Datos de entrada tal como se descargan / input data as downloaded
│   ├── sentinel1_hyp3/       Pares Sentinel-1 procesados por ASF HyP3 (INSAR_GAMMA, ZIP)
│   ├── nisar_gunw/           Interferogramas NISAR GUNW cosísmicos (HDF5)
│   ├── nisar_gunw_pre/       NISAR GUNW presísmicos (control de coherencia)
│   ├── ucsd_los/             LOS de ALOS-2 y NISAR publicado por Scripps/UCSD
│   ├── umbra_gec/            Imágenes Umbra GEC (banda X)
│   ├── vantor/ · planet/     Imágenes ópticas (CC BY-NC; no se redistribuyen)
│   ├── gacos/                Mapas de retraso troposférico cenital (ZTD) de GACOS, una subcarpeta por pasada
│   ├── danio_referencia/     Daño por edificio (HOTOSM + Copernicus EMS), danio_referencia.gpkg
│   ├── mapas_base/           Límites, fallas activas (GEM), vías y costa (OSM), epicentros (USGS)
│   └── auxiliares/           DEM y capas auxiliares de HyP3
├── 02_procesados/            Productos en la grilla común (GeoTIFF, LOS en m)
│   ├── sentinel1/ · nisar/            Cosísmicos: *_los_m.tif, *_los_iono_m.tif (NISAR), *_coh.tif,
│   │                                  *_los_gacos_m.tif (troposfera GACOS) y *_los_tropo_m.tif (prueba fase–altura)
│   ├── sentinel1_pre/ · nisar_pre/    Presísmicos (coherencia)
│   ├── ucsd/                 Productos UCSD convertidos a GeoTIFF
│   ├── mosaicos/             Mosaicos por familia y dirección, costuras y procedencia
│   ├── descomposicion/       Este/Vertical C y L con GACOS (artículo)
│   ├── descomposicion_sin_tropo/ · descomposicion_tropo/   Variantes sin corrección y con fase–altura
│   ├── troposfera/           Validación GACOS y fase–altura; Tablas S10–S11
│   ├── metricas_insar/       Métricas por producto y comparación con UCSD
│   └── recortes_zonas/       Recortes de las ventanas de banda X
├── 03_resultados/
│   ├── coherencia/           ΔCOH por edificio y pasada (Fig. 8, Tabla S4)
│   ├── banda_x/              Índices X, co-registro y sensibilidad (Fig. 9, Tablas S5–S7)
│   └── danio_deformacion/    Variables por edificio, clases y regresiones (Fig. 10, Tablas S8–S9)
├── 04_figuras/
│   ├── borradores/           Figuras del texto principal (es/en; pdf, eps, tiff, png)
│   └── suplemento/           Figuras del material suplementario
├── 05_documentacion/
│   ├── tablas/               Tablas 1–2 y S1–S3 (CSV, es/en)
│   ├── logs/                 Registro de cada ejecución del cuaderno
│   ├── pasos_ejecutados/     Huella de cada paso (qué se corrió, cuándo y con qué código)
│   ├── auditoria_correcciones/   Correcciones que trae cada producto (paso `auditoria`)
│   ├── alineacion_manual_local/  Desfases de co-registro Umbra–óptico
│   └── fuentes_*/ · seleccion_zonas_danio/ · alos2_escenas/   Fuentes y selección de sitios
└── 06_articulo/              Paquete final: figuras/, tablas/, suplementario/ (es/en)
```

## Cómo se usan / How they are used

| Carpeta / Folder | Lo crea / Created by | Lo usa / Used by |
|---|---|---|
| `01_datos_crudos/` | `descargas`, `hyp3_estado`, `presismico`, `ucsd_los`, `gacos_descarga`, `danio_ref`, `mapas_base`, `vantor` | todos los pasos de conversión / all conversion steps |
| `02_procesados/` | `nisar_tif`, `s1_tif`, `gacos`, `tropo`, `mosaico`, `descomp`, `insar_metricas` | figuras y tablas InSAR, daño / InSAR figures and tables, damage |
| `03_resultados/` | `danio_coh`, `banda_x`, `danio_deform` | Figs. 8–10, Tabla 3, Tablas S4–S9 |
| `04_figuras/`, `05_documentacion/tablas/` | pasos de figuras y `tablas` / figure steps and `tablas` | `paquete` |
| `06_articulo/` | `paquete` | entrega final / final deliverable |

🇪🇸 Los nombres de archivo y la convención de signo (LOS + hacia el satélite, en m en los GeoTIFF y en mm en figuras y tablas) se describen en [`METODOLOGIA.md`](METODOLOGIA.md). Las imágenes ópticas de Vantor y Planet tienen licencia CC BY-NC 4.0 y no se redistribuyen; se obtienen de sus programas de datos abiertos (ver Datos y recursos del artículo).
🇬🇧 File names and the sign convention (LOS positive toward the satellite; meters in GeoTIFFs, millimeters in figures and tables) are described in [`METODOLOGIA.md`](METODOLOGIA.md). Vantor and Planet optical imagery is CC BY-NC 4.0 and is not redistributed; it is obtained from their open-data programs.
