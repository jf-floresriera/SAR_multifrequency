<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0b2545,50:13315c,100:1d7874&height=190&section=header&text=GUAIRA-SAR&fontSize=58&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=De%20la%20falla%20a%20la%20fachada%20%C2%B7%20From%20fault%20to%20fa%C3%A7ade&descAlignY=60&descSize=18" alt="GUAIRA-SAR">
</p>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=18&pause=1100&color=1D7874&center=true&vCenter=true&width=760&lines=Banda+C+%C2%B7+Sentinel-1+(5%2C5+cm);Banda+L+%C2%B7+NISAR+%2B+ALOS-2+(23%2C8+cm);Banda+X+%C2%B7+Umbra+a+0%2C35+m%2Fp%C3%ADxel;Doblete+s%C3%ADsmico+Mw+7%2C2+%2B+7%2C5+%C2%B7+24+jun+2026;Deformaci%C3%B3n+%2B+da%C3%B1o+edificio+por+edificio" alt="Bandas C, L y X">
</p>

<p align="center">
  <a href="https://colab.research.google.com/github/jf-floresriera/SAR_multifrequency/blob/main/notebooks/00_Maestro.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Abrir en Colab"></a>
  <img src="https://img.shields.io/badge/SRL-Focus%20Section%202026-8A2BE2" alt="SRL">
  <img src="https://img.shields.io/badge/env%C3%ADo-21%20dic%202026-d1495b" alt="Envío">
  <img src="https://img.shields.io/badge/c%C3%B3digo-MIT-blue" alt="MIT">
  <img src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/salidas-ES%20%2F%20EN-1d7874" alt="ES/EN">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/figuras%20listas-6%20%2F%2010-2a9d8f?style=for-the-badge" alt="Figuras">
  <img src="https://img.shields.io/badge/en%20curso-4-e9c46a?style=for-the-badge" alt="En curso">
  <img src="https://img.shields.io/badge/sin%20c%C3%B3digo-0-2a9d8f?style=for-the-badge" alt="Sin código">
  <img src="https://img.shields.io/badge/tablas-3%20%2F%203-2a9d8f?style=for-the-badge" alt="Tablas">
</p>

> 🇪🇸 **De la falla a la fachada:** observaciones SAR multifrecuencia (bandas C, L y X) y ópticas de alta resolución del doblete sísmico del 24 de junio de 2026 en Venezuela, a lo largo de la costa de La Guaira. Flujo reproducible con datos abiertos para la sección especial de *Seismological Research Letters* **2026 Venezuela, Colombia and Panama Earthquakes**.
>
> 🇬🇧 **From fault to façade:** multi-frequency SAR (C-, L- and X-band) and high-resolution optical observations of the 24 June 2026 Venezuela earthquake doublet along the La Guaira coast. Reproducible, open-data workflow for the *SRL* Focus Section.

---

## 🧭 Estado del artículo / *Paper status* · 01-dic-2026

```text
Figuras (texto principal)  ████████████░░░░░░░░  6 listas · 4 por regenerar con la paleta final
Tablas                     ████████████████████  3 listas
Banda X (alineación+Fig.9) ████████████████████  terminado
Mosaico NISAR ASC          ████████████████████  corregido y regenerado
Paletas                    ████████████████████  elegidas: roma_r · romaO · batlow
Manuscrito                 ███░░░░░░░░░░░░░░░░░  esquema
```

| Fig. | 🇪🇸 Contenido · 🇬🇧 *Content* | Estado | Qué falta / *To do* |
|:---:|---|:---:|---|
| 1 | Ubicación: Sudamérica, región, costa · *Location* | ✅ | rótulo «Guyana» |
| 2 | Cobertura de sensores + línea de tiempo · *Coverage + timeline* | 🟡 | recorte 9,5–12,3°N, recuadro, huellas ALOS-2 |
| 3 | Franjas C vs L · *Fringes* | 🟡 | regenerar con la paleta final (roma_r / romaO) |
| 4 | LOS C vs L · *LOS* | 🟡 | regenerar con roma_r (mosaico NISAR ASC ya corregido) |
| 5 | Este/Vertical C y L, L − C · *East/Up* | 🟡 | regenerar tras el arreglo NISAR · GNSS CCS1 |
| 6 | Perfil C vs L (validación cruzada) · *Profile* | ✅ | escalón de 300 mm corregido |
| 7 | Coherencia por banda y cobertura del suelo · *Coherence by land cover* | ✅ | — |
| 8 | Pérdida de coherencia C vs L por clase de daño · *ΔCOH* | ✅ | — |
| 9 | Índices de banda X por edificio (Umbra 48° y 27°) · *X-band indices* | ✅ | — |
| 10 | Daño vs deformación y distancia a la falla · *Damage vs deformation* | ✅ | — |

| Tabla | Contenido | Estado |
|:---:|---|:---:|
| 1 | Datos · *Data* | ✅ |
| 2 | Procesamiento · *Processing* | ✅ |
| 3 | Detección de daño por banda (ΔCOH C/L + índices X) · *Damage detection by band* | ✅ |
| S1–S4 | Calidad, mosaicos, comparación con UCSD, ΔCOH completa | ✅ |

---

## 🔬 Resultados clave / *Key results*

| | 🇪🇸 | 🇬🇧 |
|---|---|---|
| 🛰️ **C vs L** | Sentinel-1 ASC (C) y NISAR DESC (L) coinciden casi línea por línea en el perfil costero; los signos opuestos NISAR vs ALOS-2/S-1 se explican por la mirada (NISAR mira a la izquierda). | S-1 ASC and NISAR DESC agree almost line by line; opposite signs explained by look side. |
| 🧩 **NISAR** | Productos con corrección ionosférica ≈ UCSD (MAD 13–20 mm). Franja de 8 km mal desenvuelta en el borde este de T162A F007 → recortada; costura 148 → 28 mm. | Iono-corrected products ≈ UCSD; an 8 km mis-unwrapped swath-edge strip was trimmed. |
| 📉 **ΔCOH** | Coherencia co-sísmica en banda L: 0,21 destruido · 0,41 dañado · 0,55 sin daño. La banda L separa mejor el colapso (δ 0,25–0,32) que la C (0,15–0,19). | L-band separates collapse better than C-band. |
| 🏚️ **Banda X** | 1 429 edificios (68 destruidos). Umbra 27°: CV local δ = −0,40 y fracción de sombra δ = −0,34 (p_Holm < 0,001). **Sin alinear, el signo se invierte** (+0,18). | Destroyed buildings look more homogeneous and less shadowed; without alignment the result flips. |
| 🧱 **Daño vs deformación** | La distancia a la falla y el gradiente LOS no predicen el daño edificio por edificio (AUC 0,47–0,52 con validación espacial): manda la vulnerabilidad y el sitio. Por eso hace falta la banda X y la coherencia. | Fault distance and LOS gradient do not predict building damage (spatial-CV AUC ≈ 0.5). |
| 🌳 **Coherencia** | En bosque la banda L conserva coherencia útil en el 60 % de los píxeles frente al 28 % de la C; en zonas urbanas la C es más alta (7 vs 12 días). | L-band keeps forest coherence; C-band higher in urban areas. |
| 📐 **Alineación** | Umbra ↔ Vantor a 0,35 m: desfases sistemáticos por escena (48°: +151…+195 E, −75…−86 N m; 27°: −40…+35 E, +90…+120 N m); error residual ≈ 5 m en terreno plano y 20–29 m en ladera urbana. | Systematic per-scene offsets; ≈ 5 m residual on flat ground. |

<table>
<tr>
<td width="50%"><img src="docs/img/fig9_indices_banda_x_es.png" alt="Fig. 9 índices de banda X"><br><sub>🇪🇸 <b>Fig. 9.</b> Índices de banda X por edificio (destruido / dañado / sin daño), Umbra 48° izq. y 27° der., con δ de Cliff alineado y sin alinear.</sub></td>
<td width="50%"><img src="docs/img/mapa_ubicacion_es.png" alt="Fig. 1 ubicación"><br><sub>🇪🇸 <b>Fig. 1.</b> Ubicación: fallas activas (GEM), epicentros (USGS) y sitios de daño.</sub></td>
</tr>
</table>

---

## 🔁 Flujo de trabajo / *Workflow*

```mermaid
flowchart LR
    A["🗂️ A · Inventario<br/>Umbra · NISAR · S-1 · ALOS-2 · Planet · Vantor"] --> B["⬇️ B · HyP3 y descargas"]
    B --> C["🌊 C · InSAR C y L<br/>LOS · ionosfera · recorte NISAR<br/>mosaicos · Este/Vertical"]
    C --> C2["📏 Comparación C vs L<br/>perfil · métricas · UCSD"]
    A --> D0["🏚️ D0 · Daño de referencia<br/>HOTOSM + Copernicus EMS"]
    D0 --> D3["📉 D3 · ΔCOH C vs L<br/>Fig. 8"]
    C --> D3
    P["💻 PC · alinear_local.py ajustar<br/>Umbra ↔ Vantor a 0,35 m"] --> D1a["🎯 D1a · banda_x<br/>mismo proceso que la PC<br/>Fig. 9 · Tabla 3 · láminas"]
    D0 --> D1a
    C2 --> E["📄 E · Figuras y tablas finales<br/>ES / EN · pdf eps tiff png"]
    D3 --> E
    D1a --> E
    E --> M["✍️ Manuscrito SRL"]
```

| 🇪🇸 Español | 🇬🇧 English |
|---|---|
| <img src="docs/img/flujo_trabajo_es.gif" width="420" alt="Flujo de trabajo animado"> | <img src="docs/img/flujo_trabajo_en.gif" width="420" alt="Animated workflow"> |

---

## 🛰️ Datos / *Data*

| 🇪🇸 Español | 🇬🇧 English |
|---|---|
| <img src="docs/img/linea_tiempo_sensores_es.gif" width="420" alt="Línea de tiempo animada"> | <img src="docs/img/linea_tiempo_sensores_en.gif" width="420" alt="Animated timeline"> |

| Banda (λ) | Sensor | Qué usamos / *What we use* | Licencia |
|---|---|---|---|
| **C** (5,55 cm) | Sentinel-1 | HyP3 INSAR_GAMMA · 033A + 025D · pares pre-sísmicos de control | Copernicus |
| **L** (23,8 cm) | NISAR | GUNW 061A, 162A (asc) · 126D, 054D (desc) · ionosfera | NASA / ISRO |
| **L** (23,8 cm) | ALOS-2 (UCSD) | LOS procesado por Scripps/UCSD (suplemento) | ver cita UCSD |
| **X** (3,1 cm) | Umbra | GEC 30-jun (48° izq.) y 2-jul (27° der.), alineadas a mano | CC BY 4.0 |
| Óptico | Vantor · Planet | Vantor 21-mar (antes) y 29-jun (después), 0,42–0,48 m | CC BY-NC 4.0 (no se redistribuye) |
| Daño | HOTOSM · Copernicus EMS | Clase por edificio (destruido / dañado / sin daño) | ver fuentes |

| 🇪🇸 Español | 🇬🇧 English |
|---|---|
| <img src="docs/img/mapa_umbra_por_dia_es.gif" width="420" alt="Escenas Umbra por día"> | <img src="docs/img/mapa_umbra_por_dia_en.gif" width="420" alt="Umbra collects by day"> |

---

## ▶️ Cómo ejecutar / *How to run*

| Paso | 🇪🇸 | 🇬🇧 |
|:---:|---|---|
| 1 | Abra el **[cuaderno maestro](https://colab.research.google.com/github/jf-floresriera/SAR_multifrequency/blob/main/notebooks/00_Maestro.ipynb)** y corra la **celda 0** (instala, baja el código de GitHub, monta Drive, registra la versión). | Open the **master notebook** and run **cell 0**. |
| 2 | Siga las secciones **en orden: 0 → A → B → C → D → E**. Cada paso es `P("id")`; lo ya hecho se omite (`forzar=True` para repetir). El anexo **F** no es necesario. | Run sections in order; each step is `P("id")`. Appendix F is optional. |
| 3 | Todo lo impreso queda en `05_documentacion/logs/` y cada sesión registra el commit usado. | Every output is logged with its commit. |

**Alineación de la banda X en una PC** (ventana interactiva; ver [`docs/ALINEACION_LOCAL.md`](docs/ALINEACION_LOCAL.md)):

```bash
git clone https://github.com/jf-floresriera/SAR_multifrequency && cd SAR_multifrequency/src
python alinear_local.py descargar_alta --carpeta <CARPETA>          # recortes 0,35 m por zona
python alinear_local.py ajustar S1 --carpeta <CARPETA>              # arrastrar el radar · Guardar y siguiente
python estadisticas_local.py --carpeta <CARPETA>                    # registro, índices X, láminas
```

---

## 📚 Documentación / *Documentation*

| | |
|---|---|
| ⭐ [`docs/ESTADO_2026-12-01.md`](docs/ESTADO_2026-12-01.md) | Estado más reciente, decisiones y pendientes / *latest status* |
| 🎯 [`docs/ALINEACION_LOCAL.md`](docs/ALINEACION_LOCAL.md) | Alineación Umbra ↔ óptico: método, desfases, limitaciones / *X-band alignment* |
| 📝 [`docs/notas_procesamiento.md`](docs/notas_procesamiento.md) | Bitácora de decisiones / *processing log* |
| 🗺️ [`docs/REFERENCIAS_MAPA.md`](docs/REFERENCIAS_MAPA.md) | Fuentes de mapas y cita UCSD / *map sources* |
| ✍️ [`manuscrito/`](manuscrito/) | Borrador, guía de estilo y lista de verificación SRL / *manuscript* |

## 📐 Convenciones / *Conventions*

| Elemento | 🇪🇸 | 🇬🇧 |
|---|---|---|
| Signo LOS | **+ = hacia el satélite**, todos los sensores | + = toward the satellite |
| Unidades | mm en mapas y tablas | mm in maps and tables |
| Grilla InSAR | UTM 19N (EPSG:32619), 80 m · coherencia ≥ 0,3 | — |
| Banda X | UTM 19N, 0,35 m/píxel · dB relativos (GEC de 8 bits) | relative dB |
| Hora | UTC (local = UTC − 4 h) | — |
| Figuras | ES y EN · pdf, eps, tiff, png · sin título interno (SRL) | — |
| Paletas | roma_r (desplazamiento) · romaO (fase) · batlow (coherencia) · gris (Umbra) · Okabe-Ito (daño) | Crameri, CVD-safe |

## 🙏 Atribución / *Attribution*

- Contiene datos Copernicus Sentinel modificados (2026), procesados por ESA y ASF HyP3.
- Datos NISAR cortesía de NASA/JPL-Caltech e ISRO, distribuidos por ASF DAAC.
- Productos ALOS-2 y NISAR de Scripps Institution of Oceanography / UCSD (ver `docs/REFERENCIAS_MAPA.md`).
- Datos abiertos de Umbra, licencia CC BY 4.0.
- Imágenes © Vantor y © Planet Labs PBC (Crisis Response), CC BY-NC 4.0: solo en figuras con atribución, **no se redistribuyen**.

## 📄 Cita y licencia / *Citation and licence*

Código: MIT ([`LICENSE`](LICENSE)) · Citar con [`CITATION.cff`](CITATION.cff) (DOI de Zenodo en la primera versión) · Los datos conservan la licencia de cada proveedor.

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:1d7874,50:13315c,100:0b2545&height=110&section=footer" alt="">
</p>
