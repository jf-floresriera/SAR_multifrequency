# Estilo de figuras / Figure style

🇪🇸 Todas las figuras del artículo y del suplemento se dibujan con `src/estilo_figuras.py` (Matplotlib). Muestras con datos sintéticos: `docs/img/demo_estilo_{es,en}.png` y `docs/img/paletas_comparacion.png`.
🇬🇧 All article and supplement figures are drawn with `src/estilo_figuras.py` (Matplotlib). Samples with synthetic data: `docs/img/demo_estilo_{es,en}.png` and `docs/img/paletas_comparacion.png`.

## 1. Formato / Layout

| | 🇪🇸 | 🇬🇧 |
|---|---|---|
| Ancho / width | Tamaño final real: 1 columna 88 mm, 2 columnas 180 mm (`nueva_figura`) | True final size: 1 column 88 mm, 2 columns 180 mm |
| Texto / text | Arial (o Helvetica / Liberation Sans), 7 pt base; sin título interno; rótulos **(a)(b)** en negrita fuera del panel, arriba a la izquierda (`etiqueta_panel`) | Arial, 7 pt; no internal title; bold **(a)(b)** labels outside, top-left |
| Ejes / axes | Ticks hacia afuera, sin rejilla sobre los rásteres; barra de escala métrica y flecha de norte en los mapas | Outward ticks, no grid over rasters; metric scale bar and north arrow on maps |
| Mapa base / basemap | Fondo gris claro con fallas (GEM), límites, costa y vías (OSM); sin mapas base comerciales | Light grey background with faults, boundaries, coast and roads; no commercial basemaps |
| Exportación / export | `exportar()`: PDF y EPS con texto editable, TIFF LZW a 600 dpi y PNG a 300 dpi | PDF and EPS with editable text, LZW TIFF at 600 dpi and PNG at 300 dpi |

## 2. Paletas / Colour maps

| Variable | Paleta / colour map | 🇪🇸 Nota | 🇬🇧 Note |
|---|---|---|---|
| LOS, Este/Vertical, L − C | `roma_r` (Crameri), recortada 5–95 % | divergente centrada en 0 (`limites_simetricos`) | diverging, centred on 0 |
| Fase envuelta / wrapped phase | `romaO` | cíclica | cyclic |
| Coherencia / coherence | `batlow` | secuencial | sequential |
| Umbra (amplitud / amplitude) | gris / grey | estiramiento 2–98 % | 2–98 % stretch |
| Clases de daño / damage classes | Okabe-Ito | apta para daltónicos | colour-vision safe |

🇪🇸 Las paletas de Crameri son perceptualmente uniformes y aptas para daltónicos (Crameri et al., 2020). Ninguna paleta divergente conserva el signo en escala de grises, así que los mapas de desplazamiento llevan **contornos con signo** (`contornos_signo`: continuos +, discontinuos −); `prueba_gris()` muestra el efecto.
🇬🇧 Crameri colour maps are perceptually uniform and colour-vision safe. No diverging map keeps the sign in greyscale, so displacement maps carry **signed contours** (solid +, dashed −); `prueba_gris()` shows the effect.

## 3. Estadística en las figuras / Statistics in figures

🇪🇸 Diagramas de caja con mediana y rango intercuartílico (bigotes 1,5 × RIC); efecto con δ de Cliff e IC 95 % por *bootstrap*; Kruskal–Wallis con corrección de Holm en la banda X; AUC por validación cruzada espacial en bloques de 2 km (Fig. 10); intervalos de Wilson para proporciones.
🇬🇧 Box plots with median and interquartile range (whiskers 1.5 × IQR); Cliff's δ with bootstrap 95 % CI; Kruskal–Wallis with Holm correction for X-band; spatial block cross-validation AUC (2 km blocks; Fig. 10); Wilson intervals for proportions.
