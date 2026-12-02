# Flujo metodológico estilo BioRender: bosquejo y prompt / BioRender-style methodology workflow: sketch and prompt

![Bosquejo](img/flujo_metodologia_es.png)

Bosquejo dibujado con código (sin IA generativa): [`docs/hacer_bosquejo_flujo.py`](hacer_bosquejo_flujo.py) → `docs/img/flujo_metodologia_{es,en}.{png,pdf}`.
Las cifras salen del manuscrito. / Sketch drawn with code (no generative AI); numbers come from the manuscript.

## ⚠️ Antes de usar IA / Before using AI

🇪🇸 Las [guías de IA de la SSA](https://seismosoc.org/publications/ai-guidelines) (válidas para SRL) **desaconsejan** enviar figuras o
imágenes generadas con IA, salvo que la IA sea parte del método, y **exigen declarar** cualquier uso de IA para crear figuras. Por eso:
use el prompt solo para obtener **ideas de diseño** (composición, íconos, colores) y arme la figura final a mano en BioRender, PowerPoint o
Inkscape, o use el bosquejo de este repositorio, que está dibujado con código. Si una figura enviada incluye partes generadas por IA,
declárelo en el manuscrito. Además, desde 2026 la SSA pide **texto alternativo (alt-text)** para cada figura.

🇬🇧 The [SSA AI guidelines](https://seismosoc.org/publications/ai-guidelines) (which apply to SRL) **discourage** submitting AI-generated
figures or images unless AI is part of the method, and **require disclosure** of any AI use to create figures. Use the prompt only for
**design ideas** (layout, icons, colors) and build the final figure by hand in BioRender, PowerPoint or Inkscape, or use this repository's
sketch, which is drawn with code. If a submitted figure includes AI-generated parts, disclose it in the manuscript. Since 2026 SSA also
requires **alt-text** for every figure.

**Consejo / Tip:** los generadores de imágenes escriben mal los textos largos y los números. Pida el diseño **sin texto** (o con títulos
cortos) y ponga los textos después. / Image generators misspell long text and numbers: ask for the layout **without text** (or with short
titles) and add the text afterwards.

---

## 🇬🇧 Prompt (English — recommended for AI tools)

```text
Create a clean scientific workflow infographic in the visual style of BioRender: flat vector icons, white background, rounded
rectangular cards with a solid colored header strip and a pale tint of the same color inside, thin gray arrows, generous white
space, sans-serif font, no 3D, no shadows, no photographs, no decorative backgrounds. Landscape 16:9, readable when printed at
full-page width (7 inches). Use a color-vision-deficiency-friendly palette: C-band orange #D55E00, L-band green #009E73,
X-band blue #0072B2, optical purple #7B3294, reference damage gray #6B6B6B, reproducibility teal #1D7874.

Topic: multi-frequency satellite radar (SAR) study of the 24 June 2026 Mw 7.2 and 7.5 strike-slip earthquake doublet on the
La Guaira coast, Venezuela. Title idea (do not draw it inside the figure): "From fault to façade".

Layout: four columns from left to right, connected by arrows, plus one horizontal band at the bottom.

Column 1 — "Open data" (five cards, each with a simple icon):
  1. C-band · Sentinel-1 (orange; satellite icon with radar waves): wavelength 5.55 cm; 2 coseismic pairs, 7 days; 2 pre-event
     pairs; processed with ASF HyP3.
  2. L-band · NISAR (green; satellite icon): wavelength 23.8 cm; 4 tracks of geocoded unwrapped interferograms (GUNW), 12 days;
     3 pre-event pairs; external reference: UCSD-processed ALOS-2 and NISAR.
  3. X-band · Umbra (blue; small satellite icon): wavelength 3.1 cm; 2 spotlight images (GEC, 0.31 m pixels): 48° left-looking
     (30 June) and 27° right-looking (2 July).
  4. Optical · Vantor (purple; camera icon): 0.42–0.48 m; before (21 March 2026) and after (29 June 2026).
  5. Reference damage (gray; buildings icon, one building collapsed): HOTOSM + Copernicus EMS (EMSR884); 55,069 buildings in
     three classes (destroyed, damaged, undamaged).

Column 2 — "Processing" (three cards):
  A. InSAR harmonization, C and L (green): line-of-sight displacement in mm, positive toward the satellite; common 0.0008° grid;
     coherence ≥ 0.3; far-field reference > 20 km from active faults (GEM); NISAR ionospheric correction (split spectrum);
     10 km trim of the unwrapping error at the edge of track 162A; mosaics only if the seam MAD ≤ 40 mm; East–Up decomposition
     from ascending + descending geometries (North = 0). Small icon: interferogram fringes (concentric color bands).
  B. Coherence and coherence loss (orange): ESA WorldCover land cover; ΔCOH = pre-event coherence − coseismic coherence, sampled
     at each building. Small icon: speckled square becoming noisy.
  C. X-band co-registration and indices (blue): manual offset of the radar image onto the optical image at 0.35 m (100–250 m
     shift); Lee filter; local coefficient of variation; shadow and bright fractions; GLCM texture. Small icon: two overlapping
     image tiles with a double-headed arrow.
  Arrows: C-band and L-band → A and B; X-band and Optical → C; Reference damage → C (and B).

Column 3 — "Analysis" (four cards):
  1. C versus L (green): north–south profile at 66.95° W; R², RMSE; comparison with UCSD. Icon: line chart with two curves.
  2. Coherence × land cover (orange): Kruskal–Wallis test; Cliff's delta. Icon: box plots.
  3. Damage detection (blue): Kruskal–Wallis, epsilon², Holm correction, Cliff's delta with bootstrap, AUC. Icon: ROC curve.
  4. Damage versus deformation (gray): magnitude of the LOS gradient (median of tracks); distance to the fault; logistic
     regression; spatial cross-validation with 2 km blocks. Icon: map grid with blocks.
  Arrows: A → 1 and 4; B → 2 and 3; C → 3 and 4.

Column 4 — "Results" (four cards, each with one key number):
  1. Displacement: C ≈ L along the coastal profile; East R² = 0.57, Up R² = 0.21.
  2. Coherence over forest: L-band 60% versus C-band 28% of pixels with coherence ≥ 0.3.
  3. Collapse separation (AUC): C 0.57–0.60 · L 0.63–0.66 · X 0.67–0.70 (only after co-registration).
  4. Damage and deformation: AUC 0.47–0.53 — deformation does not predict building-level damage.

Bottom band — "End-to-end reproducible" (teal): four small connected boxes: Colab notebook → Google Drive (results package) →
GitHub (code) → Zenodo (DOI).

Keep all labels short. Do not invent numbers, logos or extra steps. Leave space so the exact text can be added later.
```

## 🇪🇸 Prompt (español)

```text
Crea una infografía científica limpia de un flujo de trabajo con el estilo visual de BioRender: íconos vectoriales planos, fondo
blanco, tarjetas rectangulares redondeadas con una franja de encabezado de color sólido y un tono pálido del mismo color dentro,
flechas grises finas, mucho espacio en blanco, tipografía sin serifa, sin 3D, sin sombras, sin fotografías, sin fondos
decorativos. Horizontal 16:9, legible impresa al ancho de una página (7 pulgadas). Paleta apta para daltónicos: banda C naranja
#D55E00, banda L verde #009E73, banda X azul #0072B2, óptico morado #7B3294, daño de referencia gris #6B6B6B, reproducibilidad
verde azulado #1D7874.

Tema: estudio con radar satelital (SAR) multifrecuencia del doblete sísmico de rumbo del 24 de junio de 2026 (Mw 7,2 y 7,5) en la
costa de La Guaira, Venezuela. Idea de título (no dibujarlo dentro de la figura): «De la falla a la fachada».

Disposición: cuatro columnas de izquierda a derecha unidas por flechas, y una franja horizontal abajo.

Columna 1 — «Datos abiertos» (cinco tarjetas, cada una con un ícono simple):
  1. Banda C · Sentinel-1 (naranja; satélite con ondas de radar): longitud de onda 5,55 cm; 2 pares cosísmicos de 7 días;
     2 pares previos; procesados con ASF HyP3.
  2. Banda L · NISAR (verde; satélite): 23,8 cm; 4 pasadas de interferogramas geocodificados (GUNW) de 12 días; 3 pares previos;
     referencia externa: ALOS-2 y NISAR procesados por UCSD.
  3. Banda X · Umbra (azul; satélite pequeño): 3,1 cm; 2 imágenes spotlight (GEC, píxel de 0,31 m): 48° mirando a la izquierda
     (30 de junio) y 27° a la derecha (2 de julio).
  4. Óptico · Vantor (morado; cámara): 0,42–0,48 m; antes (21 de marzo de 2026) y después (29 de junio de 2026).
  5. Daño de referencia (gris; edificios, uno colapsado): HOTOSM + Copernicus EMS (EMSR884); 55 069 edificios en tres clases
     (destruido, dañado, sin daño).

Columna 2 — «Procesamiento» (tres tarjetas):
  A. Armonización InSAR, C y L (verde): desplazamiento en la línea de vista en mm, positivo hacia el satélite; grilla común de
     0,0008°; coherencia ≥ 0,3; referencia en el campo lejano a más de 20 km de las fallas activas (GEM); corrección ionosférica
     de NISAR (división espectral); recorte de 10 km del error de desenvolvimiento en el borde de la pasada 162A; mosaicos solo si
     la costura tiene MAD ≤ 40 mm; descomposición Este–Vertical con geometrías ascendente y descendente (Norte = 0). Ícono:
     franjas interferométricas (bandas de color concéntricas).
  B. Coherencia y pérdida de coherencia (naranja): cobertura ESA WorldCover; ΔCOH = coherencia previa − coherencia cosísmica,
     muestreada en cada edificio. Ícono: cuadro con moteado que se vuelve ruidoso.
  C. Co-registro e índices de banda X (azul): desfase manual de la imagen de radar sobre la óptica a 0,35 m (corrimiento de
     100–250 m); filtro de Lee; coeficiente de variación local; fracciones de sombra y brillo; textura GLCM. Ícono: dos imágenes
     superpuestas con una flecha doble.
  Flechas: banda C y banda L → A y B; banda X y óptico → C; daño de referencia → C (y B).

Columna 3 — «Análisis» (cuatro tarjetas):
  1. C frente a L (verde): perfil norte–sur a 66,95° O; R², RMSE; comparación con UCSD. Ícono: gráfico de líneas con dos curvas.
  2. Coherencia × cobertura (naranja): prueba de Kruskal–Wallis; δ de Cliff. Ícono: diagramas de caja.
  3. Detección de daño (azul): Kruskal–Wallis, ε², corrección de Holm, δ de Cliff con bootstrap, AUC. Ícono: curva ROC.
  4. Daño frente a deformación (gris): magnitud del gradiente del LOS (mediana de pasadas); distancia a la falla; regresión
     logística; validación cruzada espacial con bloques de 2 km. Ícono: mapa cuadriculado por bloques.
  Flechas: A → 1 y 4; B → 2 y 3; C → 3 y 4.

Columna 4 — «Resultados» (cuatro tarjetas, cada una con una cifra clave):
  1. Desplazamiento: C ≈ L en el perfil costero; Este R² = 0,57, Vertical R² = 0,21.
  2. Coherencia en bosque: banda L 60 % frente a banda C 28 % de píxeles con coherencia ≥ 0,3.
  3. Separación del colapso (AUC): C 0,57–0,60 · L 0,63–0,66 · X 0,67–0,70 (solo tras el co-registro).
  4. Daño y deformación: AUC 0,47–0,53 — la deformación no predice el daño por edificio.

Franja inferior — «Reproducible de extremo a extremo» (verde azulado): cuatro recuadros pequeños unidos: cuaderno Colab → Google
Drive (paquete de resultados) → GitHub (código) → Zenodo (DOI).

Mantén las etiquetas cortas. No inventes cifras, logotipos ni pasos extra. Deja espacio para agregar el texto exacto después.
```

## Texto alternativo sugerido / Suggested alt-text

🇪🇸 Diagrama de flujo en cuatro columnas. Datos abiertos (Sentinel-1 banda C, NISAR banda L, Umbra banda X, óptico Vantor y daño de
referencia) alimentan tres pasos de procesamiento (armonización InSAR, pérdida de coherencia, co-registro e índices de banda X), que
llevan a cuatro análisis y a sus resultados clave; una franja inferior muestra la cadena reproducible Colab, Drive, GitHub y Zenodo.

🇬🇧 Four-column flowchart. Open data (C-band Sentinel-1, L-band NISAR, X-band Umbra, Vantor optical and reference damage) feed three
processing steps (InSAR harmonization, coherence loss, X-band co-registration and indices), which lead to four analyses and their key
results; a bottom band shows the reproducible chain Colab, Drive, GitHub and Zenodo.
