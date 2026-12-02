<!-- ═══════════════════════════ ANIMATED HEADER ═══════════════════════════ -->
<p align="right"><b>🇬🇧 English</b> · <a href="README.es.md">🇪🇸 Español</a></p>
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0b2545,50:13315c,100:1d7874&height=220&section=header&text=GUAIRA-SAR&fontSize=60&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=From%20fault%20to%20fa%C3%A7ade%20%C2%B7%20C-%2C%20L-%20and%20X-band%20%C2%B7%20Venezuela%202026&descAlignY=58&descSize=18" width="100%" alt="GUAIRA-SAR"/>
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
  <img src="https://img.shields.io/badge/figures-10%20%2F%2010-2a9d8f?style=for-the-badge" alt="Figures"/>
  <img src="https://img.shields.io/badge/tables-3%20%2F%203-2a9d8f?style=for-the-badge" alt="Tables"/>
  <img src="https://img.shields.io/badge/manuscript-ES%20%2B%20EN-2a9d8f?style=for-the-badge" alt="Manuscript"/>
  <img src="https://img.shields.io/badge/submission-21%20Dec%202026-d1495b?style=for-the-badge" alt="Submission"/>
</p>

<p align="center">
  <a href="#-the-article">Article</a> ·
  <a href="#-status">Status</a> ·
  <a href="#-key-results">Results</a> ·
  <a href="#%EF%B8%8F-figure-gallery">Figures</a> ·
  <a href="#-workflow">Workflow</a> ·
  <a href="#%EF%B8%8F-data">Data</a> ·
  <a href="#%EF%B8%8F-how-to-run">Run</a> ·
  <a href="#-documentation">Documentation</a>
</p>

---

## 📄 The article

> **From fault to façade:** multi-frequency SAR (C-, L- and X-band) and high-resolution optical observations of the 24 June 2026 Venezuela earthquake doublet along the La Guaira coast.

Article in preparation for the *Seismological Research Letters* focus section **2026 Venezuela, Colombia and Panama Earthquakes**. All processing is reproducible and uses open data: every figure and table comes out of the [master notebook](notebooks/00_Maestro.ipynb), and every result is tied to a commit.

**Central question:** what does each radar band see of the same earthquake, from fault deformation to the damage of each building?

<table>
<tr>
<td width="58%" align="center"><img src="docs/img/franjas_nisar_animadas_en.gif" alt="Animated NISAR fringes"><br><sub>🌊 <b>From the fault…</b> NISAR (L-band) interferometric fringes: each color cycle is 119 mm of displacement toward the satellite.</sub></td>
<td width="42%" align="center"><img src="docs/img/alineacion_umbra_animada_en.gif" alt="Animated Umbra co-registration"><br><sub>🏚️ <b>…to the façade:</b> the Umbra image (X-band) slides ~100 m until it matches the buildings; without this co-registration the damage result reverses.</sub></td>
</tr>
</table>

---

## 🧭 Status

```text
Figures (main text)         ████████████████████  10 / 10
Tables                      ████████████████████   3 / 3
X-band (alignment + Fig. 9) ████████████████████  done
Ascending NISAR mosaic      ████████████████████  fixed (track edge)
Color maps                  ████████████████████  roma_r · romaO · batlow
Manuscript ES / EN          ██████████████████░░  complete · SRL Word · authors and SSA format pending
```

| Fig. | Content | Status |
|:---:|---|:---:|
| 1 | Location: South America, region and coast, with faults and epicenters | ✅ |
| 2 | Sensor coverage, reference cities and acquisition geometry (including Umbra) | ✅ |
| 3 | Interferometric fringes, C vs L | ✅ |
| 4 | LOS displacement, C vs L | ✅ |
| 5 | East and Up components per band and L − C | ✅ |
| 6 | C vs L profile (cross-validation between bands) | ✅ |
| 7 | Coherence by band and land cover (ESA WorldCover) | ✅ |
| 8 | Coherence loss (ΔCOH) by damage class, C vs L | ✅ |
| 9 | X-band: pre/post optical + co-registered Umbra (S2, S1) and the most separating indices | ✅ |
| 10 | Damage versus deformation and distance to the fault | ✅ |

**Tables:** 1 data · 2 processing · 3 damage detection by band. **Supplement:** Figs. S1–S10 and Tables S1–S9 (index on Drive, `06_articulo/INDEX_en.md`). **Pending:** authors and affiliations, access dates, SSA reference format.

---

## 🔬 Key results

| | Result |
|---|---|
| 🛰️ **C vs L** | Ascending Sentinel-1 and descending NISAR agree almost line by line along the coastal profile: an independent cross-validation between bands. |
| 🧩 **NISAR** | The ionosphere-corrected products agree with UCSD (MAD 13–20 mm). An 8-km strip with incorrectly unwrapped phase at the edge of track 162A was trimmed: the seam dropped from 148 to 28 mm. |
| 🌳 **Coherence** | Over forest, L-band retains usable coherence in 60% of pixels versus 28% in C-band; over urban areas C-band is higher (7 versus 12 days). |
| 📉 **ΔCOH** | L-band separates collapse better: AUC 0.63–0.66 versus 0.57–0.60 in C-band. |
| 🏚️ **X-band** | 1429 buildings: destroyed ones look more homogeneous and with less shadow (local CV δ = −0.40, AUC 0.70). **Without co-registration the result reverses.** |
| 🧱 **Damage vs deformation** | Neither distance to the fault nor the LOS gradient predicts building damage (AUC ≈ 0.5 with spatial cross-validation): site and vulnerability dominate. |

---

## 🖼️ Figure gallery

<table>
<tr>
<td width="50%"><img src="docs/img/articulo/fig01_ubicacion_en.jpg" alt="Fig. 1"><br><sub><b>Fig. 1.</b> Location, active faults (GEM) and epicenters (USGS).</sub></td>
<td width="50%"><img src="docs/img/articulo/fig02_cobertura_en.jpg" alt="Fig. 2"><br><sub><b>Fig. 2.</b> Coverage of Sentinel-1, NISAR, ALOS-2, Umbra and Vantor; flight and look geometry.</sub></td>
</tr>
<tr>
<td><img src="docs/img/articulo/fig03_franjas_en.jpg" alt="Fig. 3"><br><sub><b>Fig. 3.</b> Interferometric fringes in C- and L-band.</sub></td>
<td><img src="docs/img/articulo/fig04_los_C_vs_L_en.jpg" alt="Fig. 4"><br><sub><b>Fig. 4.</b> Line-of-sight displacement, C vs L (± 400 mm).</sub></td>
</tr>
<tr>
<td><img src="docs/img/articulo/fig05_este_vertical_en.jpg" alt="Fig. 5"><br><sub><b>Fig. 5.</b> East and Up components per band and L − C difference.</sub></td>
<td><img src="docs/img/articulo/fig06_perfil_en.jpg" alt="Fig. 6"><br><sub><b>Fig. 6.</b> Profile at 66.95° W: C vs L cross-validation.</sub></td>
</tr>
<tr>
<td><img src="docs/img/articulo/fig07_coherencia_cobertura_en.jpg" alt="Fig. 7"><br><sub><b>Fig. 7.</b> Coseismic coherence by band and land cover.</sub></td>
<td><img src="docs/img/articulo/fig08_dcoh_en.jpg" alt="Fig. 8"><br><sub><b>Fig. 8.</b> Coherence loss by damage class, C vs L.</sub></td>
</tr>
<tr>
<td><img src="docs/img/articulo/fig09_banda_x_en.jpg" alt="Fig. 9"><br><sub><b>Fig. 9 (indices).</b> Building-level X-band indices (Umbra), aligned and unaligned. Panel (a), with the Vantor images, is on Drive only.</sub></td>
<td><img src="docs/img/articulo/fig10_danio_deformacion_en.jpg" alt="Fig. 10"><br><sub><b>Fig. 10.</b> Damage versus fault distance and LOS gradient; ROC curves with spatial validation.</sub></td>
</tr>
</table>

<sub>Spanish versions: `docs/img/articulo/*_es.jpg`. Plates with Vantor imagery (CC BY-NC) are not published here; they are on Drive, `06_articulo/`.</sub>

---

## 🔁 Workflow

```mermaid
flowchart LR
    A["🗂️ A · Inventory<br/>Umbra · NISAR · S-1 · ALOS-2 · Planet · Vantor"] --> B["⬇️ B · HyP3 and downloads"]
    B --> C["🌊 C · InSAR C and L<br/>ionosphere · NISAR edge trim<br/>mosaics · East/Up"]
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
    K --> M["✍️ SRL manuscript<br/>Word ES / EN"]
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

| 🇪🇸 Español | 🇬🇧 English |
|---|---|
| <img src="docs/img/linea_tiempo_sensores_es.gif" width="420" alt="Línea de tiempo animada"> | <img src="docs/img/linea_tiempo_sensores_en.gif" width="420" alt="Animated timeline"> |

---

## ▶️ How to run

1. Open the **[master notebook in Colab](https://colab.research.google.com/github/jf-floresriera/SAR_multifrequency/blob/main/notebooks/00_Maestro.ipynb)** and run **cell 0** (installs, pulls the code, mounts Drive and logs the version).
2. Follow the sections in order: **0 → A → B → C → D → E**. Each step is `P("id")`; steps already done are skipped (`forzar=True` to repeat). Appendix **F** is not needed. The last step, `P("paquete")`, gathers the final figures, tables and supplement into `06_articulo/`.
3. If Colab RAM fills up, restart the session, run cell 0 and repeat only the missing step.

**X-band alignment on a PC** (interactive window; see [`docs/ALINEACION_LOCAL.md`](docs/ALINEACION_LOCAL.md)):

```bash
git clone https://github.com/jf-floresriera/SAR_multifrequency && cd SAR_multifrequency/src
python alinear_local.py descargar_alta --carpeta <FOLDER>    # 0.35 m crops per zone
python alinear_local.py ajustar S1 --carpeta <FOLDER>        # drag the radar · Save and next
python estadisticas_local.py --carpeta <FOLDER>              # registration, X indices, plates, Fig. 9
```

**SRL Word manuscript** (Spanish and English, with tables and figures): `python manuscrito/hacer_word.py --raiz <GUAIRA-SAR folder>`.

Script names are in Spanish; [`docs/SCRIPTS.md`](docs/SCRIPTS.md) gives an English description of each one.

---

## 📚 Documentation

| | |
|---|---|
| ▶️ [`docs/REPRODUCE.md`](docs/REPRODUCE.md) | **How to reproduce the article from scratch** (accounts, order of steps, what each step needs) |
| ⭐ [`docs/ESTADO_2026-12-02.md`](docs/ESTADO_2026-12-02.md) | Status, decisions and pending items (Spanish) |
| 🎨 [`docs/FLUJO_PROMPT.md`](docs/FLUJO_PROMPT.md) | Methodology workflow sketch (BioRender style) and a detailed prompt for design ideas |
| 🧾 [`docs/SCRIPTS.md`](docs/SCRIPTS.md) | What each script does, in English and Spanish |
| 🎯 [`docs/ALINEACION_LOCAL.md`](docs/ALINEACION_LOCAL.md) | Umbra ↔ optical co-registration: method, offsets and limitations |
| 📝 [`docs/notas_procesamiento.md`](docs/notas_procesamiento.md) | Log of every processing decision |
| 🗺️ [`docs/REFERENCIAS_MAPA.md`](docs/REFERENCIAS_MAPA.md) | Map sources and UCSD citation |
| ✍️ [`manuscrito/`](manuscrito/) | Manuscript in Spanish and English (`manuscrito_SRL_{es,en}.md`), SRL Word generator (`hacer_word.py`) and checklist |
| 📦 [`src/paquete_articulo.py`](src/paquete_articulo.py) | Gathers Figs. 1–10, Tables 1–3 and the supplement on Drive `06_articulo/`, numbered as in the manuscript |

## 📐 Conventions

LOS with **+ = toward the satellite** for all sensors · millimeters · 0.0008° InSAR grid (≈ 88 m) and coherence ≥ 0.3 · X-band at 0.35 m/pixel in relative dB · UTC time · figures in Spanish and English (pdf, eps, tiff and png), no internal title · color-vision-deficiency-friendly Crameri color maps: **roma_r** (displacement), **romaO** (phase), **batlow** (coherence).

## 🙏 Attribution

Contains modified Copernicus Sentinel data (2026) processed by ESA and ASF HyP3 · NISAR data from NASA/JPL-Caltech and ISRO distributed by ASF DAAC · ALOS-2 and NISAR products from Scripps/UCSD · Umbra open data (CC BY 4.0) · imagery © Vantor and © Planet Labs PBC (CC BY-NC 4.0), only in figures with attribution.

## 📄 Citation and license

Code under the MIT license ([`LICENSE`](LICENSE)) · cite with [`CITATION.cff`](CITATION.cff) (Zenodo DOI in the submitted version) · data keep each provider's license.

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:1d7874,50:13315c,100:0b2545&height=120&section=footer" width="100%" alt=""/>
</p>
