<!-- ═══════════════════════════ ENCABEZADO ANIMADO ═══════════════════════════ -->
<p align="right"><a href="README.md">🇬🇧 English</a> · <b>🇪🇸 Español</b></p>
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0b2545,50:13315c,100:1d7874&height=220&section=header&text=GUAIRA-SAR&fontSize=60&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=De%20la%20falla%20a%20la%20fachada%20%C2%B7%20bandas%20C%2C%20L%20y%20X%20%C2%B7%20Venezuela%202026&descAlignY=58&descSize=18" width="100%" alt="GUAIRA-SAR"/>
</p>

<p align="center">
  <b>Autor: <a href="https://github.com/jf-floresriera">Jesús Enrique Flores Riera</a></b> · Universidad Nacional de Colombia
</p>

<p align="center">
  <a href="https://colab.research.google.com/github/jf-floresriera/SAR_multifrequency/blob/main/notebooks/00_Maestro.ipynb">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=900&color=1D7874&center=true&vCenter=true&width=780&lines=Doblete+s%C3%ADsmico+Mw+7%2C2+%2B+7%2C5+%C2%B7+24+jun+2026+%F0%9F%8C%8E;Banda+C+%C2%B7+Sentinel-1+%E2%86%94+Banda+L+%C2%B7+NISAR+%F0%9F%9B%B0%EF%B8%8F;Banda+X+%C2%B7+Umbra+a+0%2C35+m%2Fp%C3%ADxel+%F0%9F%8F%9A%EF%B8%8F;Coherencia+%2B+textura+%E2%86%92+da%C3%B1o+edificio+por+edificio+%F0%9F%94%AC" alt="Typing SVG"/>
  </a>
</p>

<p align="center">
  <a href="https://colab.research.google.com/github/jf-floresriera/SAR_multifrequency/blob/main/notebooks/00_Maestro.ipynb"><img src="https://img.shields.io/badge/Google%20Colab-cuaderno%20maestro-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Colab"/></a>
  <img src="https://img.shields.io/badge/Python-3.10+-1d7874?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Sentinel--1-banda%20C-d55e00?style=for-the-badge" alt="Sentinel-1"/>
  <img src="https://img.shields.io/badge/NISAR-banda%20L-009e73?style=for-the-badge" alt="NISAR"/>
  <img src="https://img.shields.io/badge/Umbra-banda%20X-0072b2?style=for-the-badge" alt="Umbra"/>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/SRL-Focus%20Section%202026-8A2BE2?style=for-the-badge" alt="SRL"/>
  <a href="https://doi.org/10.5281/zenodo.24792900"><img src="https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24792900-1682D4?style=for-the-badge" alt="DOI"/></a>
  <img src="https://img.shields.io/badge/licencia-MIT-2a9d8f?style=for-the-badge" alt="MIT"/>
</p>

<p align="center">
  <a href="#-el-artículo">Artículo</a> ·
  <a href="#-resultados-clave">Resultados</a> ·
  <a href="#%EF%B8%8F-galería-de-figuras">Figuras</a> ·
  <a href="#-flujo-de-trabajo">Flujo</a> ·
  <a href="#%EF%B8%8F-datos">Datos</a> ·
  <a href="#%EF%B8%8F-cómo-ejecutar">Ejecutar</a> ·
  <a href="#-documentación">Documentación</a>
</p>

---

## 📄 El artículo

> **De la falla a la fachada:** observaciones SAR multifrecuencia (bandas C, L y X) y ópticas de alta resolución del doblete sísmico del 24 de junio de 2026 en Venezuela, a lo largo de la costa de La Guaira.
> *From fault to facade: multi-frequency SAR (C-, L- and X-band) and high-resolution optical observations of the 24 June 2026 Venezuela earthquake doublet along the La Guaira coast.*

Artículo para la sección especial de *Seismological Research Letters* **2026 Venezuela, Colombia and Panama Earthquakes**. Todo el procesamiento es reproducible y usa datos abiertos: cada figura y cada tabla salen del [cuaderno maestro](notebooks/00_Maestro.ipynb), y cada resultado queda ligado a un commit.

**Pregunta central:** ¿qué ve cada banda de radar del mismo sismo, desde la deformación de la falla hasta el daño de cada edificio?

<table>
<tr>
<td width="58%" align="center"><img src="docs/img/franjas_nisar_animadas_es.gif" alt="Franjas NISAR animadas"><br><sub>🌊 <b>De la falla…</b> franjas interferométricas de NISAR (banda L): cada ciclo de color es 119 mm de desplazamiento hacia el satélite.</sub></td>
<td width="42%" align="center"><img src="docs/img/alineacion_umbra_animada_es.gif" alt="Co-registro Umbra animado"><br><sub>🏚️ <b>…a la fachada:</b> la Umbra (banda X) se desliza ~100 m hasta coincidir con los edificios; sin este co-registro el resultado de daño se invierte.</sub></td>
</tr>
</table>

---

## 🔬 Resultados clave

| | Resultado |
|---|---|
| 🛰️ **C vs L** | Ambas bandas registran el mismo movimiento hacia el oeste del bloque continental (hasta ~400 mm), como se espera de un deslizamiento dextral en la falla de San Sebastián; Sentinel-1 ascendente y NISAR descendente tienen la misma forma en el perfil costero. NISAR resuelve la componente Este en el 44 % de la tierra frente al 14 % de Sentinel-1. |
| 🌦️ **Troposfera** | Corregida con GACOS (modelo meteorológico, independiente del interferograma): error del campo lejano agrupado 25,7 → 21,9 mm; acuerdo C–L Este R² 0,57 → 0,62 y Vertical 0,21 → 0,28. La regresión empírica fase–altura se descartó porque absorbe deformación. |
| 🌳 **Coherencia** | En bosque, la banda L conserva coherencia útil en el 60 % de los píxeles frente al 28 % en banda C; en zonas construidas la C es mayor (7 frente a 12 días). |
| 📉 **ΔCOH** | La banda L separa mejor el colapso: AUC 0,63–0,66 frente a 0,57–0,60 en banda C. |
| 🏚️ **Banda X** | 1429 edificios: los destruidos tienen menor coeficiente de variación local y menos sombra (δ = −0,40, AUC 0,70). **Sin co-registro el resultado se invierte.** |
| 🧱 **Daño vs deformación** | Ni la distancia a la falla ni el gradiente del LOS predicen el daño por edificio (AUC 0,47–0,54 con validación cruzada espacial). |

---

## 🖼️ Galería de figuras

<table>
<tr>
<td width="50%"><img src="docs/img/articulo/fig01_ubicacion_es.jpg" alt="Fig. 1."><br><sub><b>Fig. 1.</b> Ubicación, fallas activas (GEM) y epicentros (USGS).</sub></td>
<td width="50%"><img src="docs/img/articulo/fig02_datos_cobertura_es.jpg" alt="Fig. 2."><br><sub><b>Fig. 2.</b> Huellas de los datos y geometría de adquisición.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/img/articulo/fig03_flujo_trabajo_es.jpg" alt="Fig. 3."><br><sub><b>Fig. 3.</b> Flujo de trabajo por pregunta.</sub></td>
<td width="50%"><img src="docs/img/articulo/fig04_los_C_vs_L_es.jpg" alt="Fig. 4."><br><sub><b>Fig. 4.</b> Desplazamiento en la línea de vista, C vs L (±400 mm).</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/img/articulo/fig05_perfil_es.jpg" alt="Fig. 5."><br><sub><b>Fig. 5.</b> Perfil norte–sur a 66,95° O.</sub></td>
<td width="50%"><img src="docs/img/articulo/fig06_este_vertical_es.jpg" alt="Fig. 6."><br><sub><b>Fig. 6.</b> Componentes Este y Vertical por banda y L − C.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/img/articulo/fig07_coherencia_cobertura_es.jpg" alt="Fig. 7."><br><sub><b>Fig. 7.</b> Coherencia cosísmica por banda y cobertura del suelo.</sub></td>
<td width="50%"><img src="docs/img/articulo/fig08_perdida_coherencia_es.jpg" alt="Fig. 8."><br><sub><b>Fig. 8.</b> Pérdida de coherencia (ΔCOH) por clase de daño, C vs L.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/img/articulo/fig09_indices_banda_x_es.jpg" alt="Fig. 9 (índices)."><br><sub><b>Fig. 9 (índices).</b> Índices de banda X por edificio (Fig. S10). Los paneles con imágenes Vantor (CC BY-NC) no se reproducen aquí.</sub></td>
<td width="50%"><img src="docs/img/articulo/fig10_danio_deformacion_es.jpg" alt="Fig. 10."><br><sub><b>Fig. 10.</b> Daño frente a distancia a la falla y gradiente del LOS; curvas ROC con validación cruzada espacial.</sub></td>
</tr>
</table>

<sub>Versiones en inglés: `docs/img/articulo/*_en.jpg`. Las figuras en resolución completa (pdf, eps, tiff, png) las produce el paso `paquete`.</sub>

---

## 🔁 Flujo de trabajo

```mermaid
flowchart LR
    A["🗂️ A · Inventario<br/>Umbra · NISAR · S-1 · ALOS-2 · Planet · Vantor"] --> B["⬇️ B · HyP3 y descargas"]
    B --> C["🌊 C · InSAR C y L<br/>ionosfera · troposfera GACOS<br/>recorte NISAR · mosaicos · Este/Vertical"]
    C --> C2["📏 C vs L<br/>perfil · métricas · UCSD"]
    C --> C7["🌳 Fig. 7<br/>coherencia × WorldCover"]
    A --> D0["🏚️ D0 · Daño de referencia<br/>HOTOSM + Copernicus EMS"]
    D0 --> D3["📉 Fig. 8 · ΔCOH C vs L"]
    C --> D3
    P["💻 PC · alinear_local.py<br/>Umbra ↔ Vantor a 0,35 m"] --> D1a["🎯 Fig. 9 · banda_x<br/>mismo proceso que la PC"]
    D0 --> D1a
    C --> D10["🧱 Fig. 10<br/>daño vs deformación"]
    D0 --> D10
    C2 --> E["📄 Figuras y tablas<br/>ES / EN · pdf eps tiff png"]
    C7 --> E
    D3 --> E
    D1a --> E
    D10 --> E
```

| 🇪🇸 Español | 🇬🇧 English |
|---|---|
| <img src="docs/img/flujo_trabajo_es.gif" width="420" alt="Flujo de trabajo animado"> | <img src="docs/img/flujo_trabajo_en.gif" width="420" alt="Animated workflow"> |

---

## 🛰️ Datos

| Banda (λ) | Sensor | Qué usamos | Licencia |
|---|---|---|---|
| **C** (5,55 cm) | Sentinel-1 | HyP3 INSAR_GAMMA · 033A + 025D · pares previos de control | Copernicus |
| **L** (23,8 cm) | NISAR | GUNW 162A, 061A (asc.) · 126D, 054D (desc.) · ionosfera | NASA / ISRO |
| **L** (23,8 cm) | ALOS-2 (UCSD) | LOS procesado por Scripps/UCSD (suplemento) | ver cita UCSD |
| **X** (3,1 cm) | Umbra | GEC 30-jun (48° izq.) y 2-jul (27° der.), co-registradas a mano | CC BY 4.0 |
| Óptico | Vantor | 21-mar (antes) y 29-jun (después), 0,42–0,48 m | CC BY-NC 4.0 (no se redistribuye) |
| Daño | HOTOSM · Copernicus EMS | Clase por edificio: destruido / dañado / sin daño | ver fuentes |
| Cobertura | ESA WorldCover 2021 | 10 m, para la Fig. 7 | CC BY 4.0 |
| Troposfera | GACOS | Mapas de retraso cenital por fecha y hora de paso | ver condiciones de GACOS |

| 🇪🇸 Español | 🇬🇧 English |
|---|---|
| <img src="docs/img/linea_tiempo_sensores_es.gif" width="420" alt="Línea de tiempo animada"> | <img src="docs/img/linea_tiempo_sensores_en.gif" width="420" alt="Animated timeline"> |

## 🗂️ Datos en Google Drive (acceso por solicitud)

Los datos de entrada, los productos intermedios y los resultados **no están en GitHub ni en Zenodo** por su tamaño (varios GB). El cuaderno los regenera desde datos abiertos en una carpeta de Google Drive con esta estructura; el detalle de cada subcarpeta, el paso que la crea y el que la usa está en [`docs/DATOS_DRIVE.md`](docs/DATOS_DRIVE.md).

```text
InSAR_LaGuaira_Resultados/GUAIRA-SAR/
├── 01_datos_crudos/     Datos de entrada tal como se descargan
│   ├── sentinel1_hyp3/      Pares Sentinel-1 (ASF HyP3, INSAR_GAMMA)
│   ├── nisar_gunw/ · nisar_gunw_pre/   NISAR GUNW cosísmicos y presísmicos (HDF5)
│   ├── ucsd_los/            LOS ALOS-2 y NISAR de Scripps/UCSD
│   ├── umbra_gec/           Umbra GEC (banda X)
│   ├── gacos/               Retraso troposférico cenital (GACOS), una carpeta por pasada
│   ├── danio_referencia/    Daño por edificio (HOTOSM + Copernicus EMS)
│   ├── mapas_base/          Fallas (GEM), vías y costa (OSM), epicentros (USGS)
│   └── vantor/ · planet/    Ópticas CC BY-NC (no se redistribuyen)
├── 02_procesados/       GeoTIFF en la grilla común: LOS (m), coherencia, GACOS,
│                        mosaicos, descomposición Este/Vertical, métricas, troposfera
├── 03_resultados/       coherencia/ · banda_x/ · danio_deformacion/
├── 04_figuras/          Figuras del texto y del suplemento (es/en)
├── 05_documentacion/    Tablas, registros de ejecución y auditoría de correcciones
└── 06_articulo/         Paquete final: figuras/, tablas/, suplementario/ (es/en)
```

La carpeta del autor, con todos los productos ya calculados, **está disponible por solicitud**: abra el enlace y pulse *Solicitar acceso*, o escriba al autor de correspondencia (Jesús Enrique Flores-Riera, jfloresr@unal.edu.co).

📁 **Carpeta de datos (acceso por solicitud):** <https://drive.google.com/drive/folders/1qtUlaHGB8_O0BUFPDRS8Tqaao61fjExb>

---

## ▶️ Cómo ejecutar

1. Abra el **[cuaderno maestro en Colab](https://colab.research.google.com/github/jf-floresriera/SAR_multifrequency/blob/main/notebooks/00_Maestro.ipynb)** y corra la **celda 0** (instala, trae el código, monta Drive y crea la carpeta del proyecto).
2. Siga las secciones en orden: **0 → A → B → C → D → E**. Cada paso es `P("id")`; lo ya hecho se omite (`forzar=True` para repetir). El último paso, `P("paquete")`, reúne figuras, tablas y suplemento finales en `06_articulo/`.
3. Si la RAM de Colab se llena, reinicie la sesión, corra la celda 0 y repita solo el paso que faltó.

**Alineación de la banda X en una PC** (ventana interactiva; ver [`docs/ALINEACION_LOCAL.md`](docs/ALINEACION_LOCAL.md)):

```bash
git clone https://github.com/jf-floresriera/SAR_multifrequency && cd SAR_multifrequency/src
python alinear_local.py descargar_alta --carpeta <CARPETA>    # recortes de 0,35 m por zona
python alinear_local.py ajustar S1 --carpeta <CARPETA>        # arrastrar el radar · Guardar y siguiente
python estadisticas_local.py --carpeta <CARPETA>              # registro, índices X, láminas, Fig. 9
```

Los nombres de los scripts están en español; [`docs/SCRIPTS.md`](docs/SCRIPTS.md) describe cada uno en ambos idiomas.

---

## 📚 Documentación

| | |
|---|---|
| ▶️ [`docs/REPRODUCE.md`](docs/REPRODUCE.md) | **Cómo reproducir el artículo desde cero** (cuentas, orden de los pasos, qué necesita cada paso) |
| 🧾 [`docs/SCRIPTS.md`](docs/SCRIPTS.md) | Qué hace cada script, en español e inglés |
| 🎯 [`docs/ALINEACION_LOCAL.md`](docs/ALINEACION_LOCAL.md) | Co-registro Umbra ↔ óptico: método, desfases y limitaciones |
| 🧪 [`docs/METODOLOGIA.md`](docs/METODOLOGIA.md) | Resumen del método enlazado con cada paso del cuaderno |
| 🗂️ [`docs/DATOS_DRIVE.md`](docs/DATOS_DRIVE.md) | Estructura de datos en Google Drive, productos y acceso por solicitud |
| 🖼️ [`docs/LISTA_FIGURAS.md`](docs/LISTA_FIGURAS.md) | Qué paso produce cada figura y tabla |
| 🗺️ [`docs/REFERENCIAS_MAPA.md`](docs/REFERENCIAS_MAPA.md) | Fuentes de mapas y cita de UCSD |
| 📦 [`src/paquete_articulo.py`](src/paquete_articulo.py) | Reúne en Drive `06_articulo/` las Figs. 1–10, Tablas 1–3 y el suplemento con la numeración del artículo |

## 📐 Convenciones

LOS con **+ = hacia el satélite** en todos los sensores · milímetros · grilla InSAR de 0,0008° (≈ 88 m) y coherencia ≥ 0,3 · banda X a 0,35 m/píxel en dB relativos · hora UTC · figuras en español e inglés (pdf, eps, tiff y png), sin título interno · paletas de Crameri aptas para daltónicos: **roma_r** (desplazamiento), **romaO** (fase), **batlow** (coherencia).

## 🙏 Atribución

Contiene datos Copernicus Sentinel modificados (2026) procesados por ESA y ASF HyP3 · datos NISAR de NASA/JPL-Caltech e ISRO distribuidos por ASF DAAC · productos ALOS-2 y NISAR de Scripps/UCSD · datos abiertos de Umbra (CC BY 4.0) · imágenes © Vantor y © Planet Labs PBC (CC BY-NC 4.0), solo en figuras con atribución.

## 📄 Cita y licencia

Código bajo licencia MIT ([`LICENSE`](LICENSE)) · citar con [`CITATION.cff`](CITATION.cff) o el DOI de Zenodo [10.5281/zenodo.24792900](https://doi.org/10.5281/zenodo.24792900) · los datos conservan la licencia de cada proveedor.

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:1d7874,50:13315c,100:0b2545&height=120&section=footer" width="100%" alt=""/>
</p>
