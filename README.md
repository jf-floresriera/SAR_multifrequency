<!-- ═══════════════════════════ ANIMATED HEADER ═══════════════════════════ -->
<p align="right"><b>🇬🇧 English</b> · <a href="README.es.md">🇪🇸 Español</a></p>
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0b2545,50:13315c,100:1d7874&height=220&section=header&text=GUAIRA-SAR&fontSize=60&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=From%20fault%20to%20facade%20%C2%B7%20C-%2C%20L-%20and%20X-band%20%C2%B7%20Venezuela%202026&descAlignY=58&descSize=18" width="100%" alt="GUAIRA-SAR"/>
</p>

<p align="center">
  <b>Author: <a href="https://github.com/jf-floresriera">Jesús Enrique Flores Riera</a></b> · Universidad Nacional de Colombia
</p>

<p align="center">
  <a href="https://colab.research.google.com/github/jf-floresriera/SAR_multifrequency/blob/main/notebooks/00_Maestro.ipynb">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=900&color=1D7874&center=true&vCenter=true&width=780&lines=Earthquake+doublet+Mw+7.2+%2B+7.5+%C2%B7+24+Jun+2026+%F0%9F%8C%8E;C-band+%C2%B7+Sentinel-1+%E2%86%94+L-band+%C2%B7+NISAR+%F0%9F%9B%B0%EF%B8%8F;X-band+%C2%B7+Umbra+at+0.35+m%2Fpixel+%F0%9F%8F%9A%EF%B8%8F;Coherence+%2B+texture+%E2%86%92+damage+building+by+building+%F0%9F%94%AC" alt="Typing SVG"/>
  </a>
</p>

<p align="center">
  <a href="https://colab.research.google.com/github/jf-floresriera/SAR_multifrequency/blob/main/notebooks/00_Maestro.ipynb"><img src="https://img.shields.io/badge/Google%20Colab-master%20notebook-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white" alt="Colab"/></a>
  <img src="https://img.shields.io/badge/Python-3.10+-1d7874?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Sentinel--1-C--band-d55e00?style=for-the-badge" alt="Sentinel-1"/>
  <img src="https://img.shields.io/badge/NISAR-L--band-009e73?style=for-the-badge" alt="NISAR"/>
  <img src="https://img.shields.io/badge/Umbra-X--band-0072b2?style=for-the-badge" alt="Umbra"/>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/SRL-Focus%20Section%202026-8A2BE2?style=for-the-badge" alt="SRL"/>
  <a href="https://doi.org/10.5281/zenodo.24792899"><img src="https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24792899-1682D4?style=for-the-badge" alt="DOI"/></a>
  <img src="https://img.shields.io/badge/license-MIT-2a9d8f?style=for-the-badge" alt="MIT"/>
</p>

<p align="center">
  <a href="#-the-article">Article</a> ·
  <a href="#-key-results">Results</a> ·
  <a href="#%EF%B8%8F-figure-gallery">Figures</a> ·
  <a href="#-workflow">Workflow</a> ·
  <a href="#%EF%B8%8F-data">Data</a> ·
  <a href="#%EF%B8%8F-how-to-run">Run</a> ·
  <a href="#-documentation">Documentation</a>
</p>

---

## 📄 The article

> **From fault to facade:** multi-frequency SAR (C-, L- and X-band) and high-resolution optical observations of the 24 June 2026 Venezuela earthquake doublet along the La Guaira coast.

Article for the *Seismological Research Letters* focus section **2026 Venezuela, Colombia and Panama Earthquakes**. All processing is reproducible and uses open data: every figure and table comes out of the [master notebook](notebooks/00_Maestro.ipynb), and every result is tied to a commit.

**Central question:** what does each radar band see of the same earthquake, from fault deformation to the damage of each building?

<table>
<tr>
<td width="58%" align="center"><img src="docs/img/franjas_nisar_animadas_en.gif" alt="Animated NISAR fringes"><br><sub>🌊 <b>From the fault…</b> NISAR (L-band) interferometric fringes: each color cycle is 119 mm of displacement toward the satellite.</sub></td>
<td width="42%" align="center"><img src="docs/img/alineacion_umbra_animada_en.gif" alt="Animated Umbra co-registration"><br><sub>🏚️ <b>…to the facade:</b> the Umbra image (X-band) slides ~100 m until it matches the buildings; without this co-registration the damage result reverses.</sub></td>
</tr>
</table>

---

## 🔬 Key results

| | Result |
|---|---|
| 🛰️ **C vs L** | Both bands record the same westward motion of the continental block (up to ~400 mm), as expected from right-lateral slip on the San Sebastián fault; ascending Sentinel-1 and descending NISAR share the same shape along the coastal profile. NISAR resolves the East component over 44% of the land versus 14% for Sentinel-1. |
| 🌦️ **Troposphere** | Corrected with GACOS (weather model, independent of the interferogram): pooled far-field error 25.7 → 21.9 mm, C–L agreement East R² 0.57 → 0.62 and Up 0.21 → 0.28. An empirical phase–elevation regression was rejected because it absorbs deformation. |
| 🌳 **Coherence** | Over forest, L-band retains usable coherence in 60% of pixels versus 28% in C-band; over built-up areas C-band is higher (7 versus 12 days). |
| 📉 **ΔCOH** | L-band separates collapse better: AUC 0.63–0.66 versus 0.57–0.60 in C-band. |
| 🏚️ **X-band** | 1429 buildings: destroyed ones show a lower local coefficient of variation and less shadow (δ = −0.40, AUC 0.70). **Without co-registration the result reverses.** |
| 🧱 **Damage vs deformation** | Neither distance to the fault nor the LOS gradient predicts building damage (AUC 0.47–0.54 with spatial cross-validation). |

---

## 🖼️ Figure gallery

<table>
<tr>
<td width="50%"><img src="docs/img/articulo/fig01_ubicacion_en.jpg" alt="Fig. 1."><br><sub><b>Fig. 1.</b> Location, active faults (GEM) and epicenters (USGS).</sub></td>
<td width="50%"><img src="docs/img/articulo/fig02_datos_cobertura_en.jpg" alt="Fig. 2."><br><sub><b>Fig. 2.</b> Data footprints and acquisition geometry.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/img/articulo/fig03_flujo_trabajo_en.jpg" alt="Fig. 3."><br><sub><b>Fig. 3.</b> Workflow by research question.</sub></td>
<td width="50%"><img src="docs/img/articulo/fig04_los_C_vs_L_en.jpg" alt="Fig. 4."><br><sub><b>Fig. 4.</b> Line-of-sight displacement, C vs L (±400 mm).</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/img/articulo/fig05_perfil_en.jpg" alt="Fig. 5."><br><sub><b>Fig. 5.</b> North–south profile at 66.95° W.</sub></td>
<td width="50%"><img src="docs/img/articulo/fig06_este_vertical_en.jpg" alt="Fig. 6."><br><sub><b>Fig. 6.</b> East and Up components per band and L − C.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/img/articulo/fig07_coherencia_cobertura_en.jpg" alt="Fig. 7."><br><sub><b>Fig. 7.</b> Coseismic coherence by band and land cover.</sub></td>
<td width="50%"><img src="docs/img/articulo/fig08_perdida_coherencia_en.jpg" alt="Fig. 8."><br><sub><b>Fig. 8.</b> Coherence loss (ΔCOH) by damage class, C vs L.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/img/articulo/fig09_indices_banda_x_en.jpg" alt="Fig. 9 (indices)."><br><sub><b>Fig. 9 (indices).</b> Building-level X-band indices (Fig. S10). The panels with Vantor imagery (CC BY-NC) are not reproduced here.</sub></td>
<td width="50%"><img src="docs/img/articulo/fig10_danio_deformacion_en.jpg" alt="Fig. 10."><br><sub><b>Fig. 10.</b> Damage versus fault distance and LOS gradient; ROC curves with spatial cross-validation.</sub></td>
</tr>
</table>

<sub>Spanish versions: `docs/img/articulo/*_es.jpg`. Full-resolution figures (pdf, eps, tiff, png) are produced by the `paquete` step.</sub>

---

## 🔁 Workflow

```mermaid
flowchart LR
    A["🗂️ A · Inventory<br/>Umbra · NISAR · S-1 · ALOS-2 · Planet · Vantor"] --> B["⬇️ B · HyP3 and downloads"]
    B --> C["🌊 C · InSAR C and L<br/>ionosphere · GACOS troposphere<br/>NISAR edge trim · mosaics · East/Up"]
    C --> C2["📏 C vs L<br/>profile · metrics · UCSD"]
    C --> C7["🌳 Fig. 7<br/>coherence × WorldCover"]
    A --> D0["🏚️ D0 · Reference damage<br/>HOTOSM + Copernicus EMS"]
    D0 --> D3["📉 Fig. 8 · ΔCOH C vs L"]
    C --> D3
    P["💻 PC · alinear_local.py<br/>Umbra ↔ Vantor at 0.35 m"] --> D1a["🎯 Fig. 9 · banda_x<br/>same process as the PC"]
    D0 --> D1a
    C --> D10["🧱 Fig. 10<br/>damage vs deformation"]
    D0 --> D10
    C2 --> E["📄 Figures and tables<br/>ES / EN · pdf eps tiff png"]
    C7 --> E
    D3 --> E
    D1a --> E
    D10 --> E
    E --> K["📦 06_articulo<br/>Figs 1–10 · supplement"]
```

| 🇪🇸 Español | 🇬🇧 English |
|---|---|
| <img src="docs/img/flujo_trabajo_es.gif" width="420" alt="Flujo de trabajo animado"> | <img src="docs/img/flujo_trabajo_en.gif" width="420" alt="Animated workflow"> |

---

## 🛰️ Data

| Band (λ) | Sensor | What we use | License |
|---|---|---|---|
| **C** (5.55 cm) | Sentinel-1 | HyP3 INSAR_GAMMA · 033A + 025D · pre-event control pairs | Copernicus |
| **L** (23.8 cm) | NISAR | GUNW 162A, 061A (asc.) · 126D, 054D (desc.) · ionosphere | NASA / ISRO |
| **L** (23.8 cm) | ALOS-2 (UCSD) | LOS processed by Scripps/UCSD (supplement) | see UCSD citation |
| **X** (3.1 cm) | Umbra | GEC 30 Jun (48° left) and 2 Jul (27° right), manually co-registered | CC BY 4.0 |
| Optical | Vantor | 21 Mar (before) and 29 Jun (after), 0.42–0.48 m | CC BY-NC 4.0 (not redistributed) |
| Damage | HOTOSM · Copernicus EMS | Class per building: destroyed / damaged / undamaged | see sources |
| Land cover | ESA WorldCover 2021 | 10 m, for Fig. 7 | CC BY 4.0 |
| Troposphere | GACOS | Zenith delay maps per date and overpass time | see GACOS terms |

| 🇪🇸 Español | 🇬🇧 English |
|---|---|
| <img src="docs/img/linea_tiempo_sensores_es.gif" width="420" alt="Línea de tiempo animada"> | <img src="docs/img/linea_tiempo_sensores_en.gif" width="420" alt="Animated timeline"> |

## 🗂️ Data on Google Drive (access on request)

Input data, intermediate products and results are **not on GitHub or Zenodo** because of their size (several GB). The notebook regenerates them from open data in a Google Drive folder with this structure; what each subfolder holds, and which step creates and uses it, is in [`docs/DATOS_DRIVE.md`](docs/DATOS_DRIVE.md).

```text
InSAR_LaGuaira_Resultados/GUAIRA-SAR/
├── 01_datos_crudos/     Input data as downloaded
│   ├── sentinel1_hyp3/      Sentinel-1 pairs (ASF HyP3, INSAR_GAMMA)
│   ├── nisar_gunw/ · nisar_gunw_pre/   NISAR GUNW coseismic and pre-seismic (HDF5)
│   ├── ucsd_los/            ALOS-2 and NISAR LOS from Scripps/UCSD
│   ├── umbra_gec/           Umbra GEC (X-band)
│   ├── gacos/               Zenith tropospheric delay (GACOS), one folder per track
│   ├── danio_referencia/    Building damage (HOTOSM + Copernicus EMS)
│   ├── mapas_base/          Faults (GEM), roads and coast (OSM), epicentres (USGS)
│   └── vantor/ · planet/    CC BY-NC optical imagery (not redistributed)
├── 02_procesados/       GeoTIFFs on the common grid: LOS (m), coherence, GACOS,
│                        mosaics, East/Up decomposition, metrics, troposphere
├── 03_resultados/       coherencia/ · banda_x/ · danio_deformacion/
├── 04_figuras/          Main-text and supplementary figures (es/en)
├── 05_documentacion/    Tables, run logs and correction audit
└── 06_articulo/         Final package: figures/, tables/, supplement/ (es/en)
```

The author's folder, with every product already computed, **is available on request**: open the link and click *Request access*, or write to the corresponding author (Jesús Enrique Flores-Riera, jfloresr@unal.edu.co).

📁 **Data folder (access on request):** <https://drive.google.com/drive/folders/1qtUlaHGB8_O0BUFPDRS8Tqaao61fjExb>

---

## ▶️ How to run

1. Open the **[master notebook in Colab](https://colab.research.google.com/github/jf-floresriera/SAR_multifrequency/blob/main/notebooks/00_Maestro.ipynb)** and run **cell 0** (installs, fetches the code, mounts Drive and creates the project folder).
2. Follow the sections in order: **0 → A → B → C → D → E**. Each step is `P("id")`; steps already done are skipped (`forzar=True` to repeat). The last step, `P("paquete")`, gathers the final figures, tables and supplement into `06_articulo/`.
3. If Colab RAM fills up, restart the session, run cell 0 and repeat only the missing step.

**X-band alignment on a PC** (interactive window; see [`docs/ALINEACION_LOCAL.md`](docs/ALINEACION_LOCAL.md)):

```bash
git clone https://github.com/jf-floresriera/SAR_multifrequency && cd SAR_multifrequency/src
python alinear_local.py descargar_alta --carpeta <FOLDER>    # 0.35 m crops per zone
python alinear_local.py ajustar S1 --carpeta <FOLDER>        # drag the radar · Save and next
python estadisticas_local.py --carpeta <FOLDER>              # registration, X indices, plates, Fig. 9
```

Script names are in Spanish; [`docs/SCRIPTS.md`](docs/SCRIPTS.md) gives an English description of each one.

---

## 📚 Documentation

| | |
|---|---|
| ▶️ [`docs/REPRODUCE.md`](docs/REPRODUCE.md) | **How to reproduce the article from scratch** (accounts, order of steps, what each step needs) |
| 🧾 [`docs/SCRIPTS.md`](docs/SCRIPTS.md) | What each script does, in English and Spanish |
| 🎯 [`docs/ALINEACION_LOCAL.md`](docs/ALINEACION_LOCAL.md) | Umbra ↔ optical co-registration: method, offsets and limitations |
| 🧪 [`docs/METODOLOGIA.md`](docs/METODOLOGIA.md) | Method summary linked to each notebook step |
| 🗂️ [`docs/DATOS_DRIVE.md`](docs/DATOS_DRIVE.md) | Google Drive data structure, products and access on request |
| 🖼️ [`docs/LISTA_FIGURAS.md`](docs/LISTA_FIGURAS.md) | Which step produces each figure and table |
| 🗺️ [`docs/REFERENCIAS_MAPA.md`](docs/REFERENCIAS_MAPA.md) | Map sources and UCSD citation |
| 📦 [`src/paquete_articulo.py`](src/paquete_articulo.py) | Gathers Figs. 1–10, Tables 1–3 and the supplement on Drive `06_articulo/`, numbered as in the article |

## 📐 Conventions

LOS with **+ = toward the satellite** for all sensors · millimeters · 0.0008° InSAR grid (≈ 88 m) and coherence ≥ 0.3 · X-band at 0.35 m/pixel in relative dB · UTC time · figures in Spanish and English (pdf, eps, tiff and png), no internal title · color-vision-deficiency-friendly Crameri color maps: **roma_r** (displacement), **romaO** (phase), **batlow** (coherence).

## 🙏 Attribution

Contains modified Copernicus Sentinel data (2026) processed by ESA and ASF HyP3 · NISAR data from NASA/JPL-Caltech and ISRO distributed by ASF DAAC · ALOS-2 and NISAR products from Scripps/UCSD · Umbra open data (CC BY 4.0) · imagery © Vantor and © Planet Labs PBC (CC BY-NC 4.0), only in figures with attribution.

## 📄 Citation and license

Code under the MIT license ([`LICENSE`](LICENSE)) · cite with [`CITATION.cff`](CITATION.cff) or the Zenodo DOI [10.5281/zenodo.24792899](https://doi.org/10.5281/zenodo.24792899) · data keep each provider's license.

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:1d7874,50:13315c,100:0b2545&height=120&section=footer" width="100%" alt=""/>
</p>
