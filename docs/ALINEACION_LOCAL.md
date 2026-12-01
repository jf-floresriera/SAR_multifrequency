# Alineación Umbra ↔ óptico en una PC / Umbra ↔ optical alignment on a PC

> 🇪🇸 Cómo se alinearon las imágenes de radar de banda X (Umbra) con las ópticas (Vantor) para las láminas de daño y la Fig. 9 / Tabla 3, y cómo repetirlo. La alineación se hace **en una PC** (ventana interactiva) y se **aplica en Colab** (`00_Maestro.ipynb`, sección **D1a**).
> 🇬🇧 How the X-band radar (Umbra) images were aligned with the optical (Vantor) images, and how to reproduce it. Alignment is done **on a PC** and **applied in Colab** (notebook section **D1a**).

## 1. Datos / Data

| Capa | Escena (catálogo abierto) | Resolución nativa | Licencia |
|---|---|---|---|
| Antes | Vantor 2026-03-21 `B160001100FF4510` | 0,42 m | CC BY-NC |
| Después | Vantor 2026-06-29 `B140001100B5CA10` | 0,48 m | CC BY-NC |
| Umbra 1 | 2026-06-30 16:11:12 UTC, 48,4° izquierda, GEC | 0,31 m | CC BY 4.0 |
| Umbra 2 | 2026-07-02 03:52:47 UTC, 26,8° derecha, GEC («sur arriba» en el archivo) | 0,31 m | CC BY 4.0 |

Las URL exactas están en `src/alinear_local.py` (`CAPAS`); son las mismas que elige `explorador_optico.lote` en Colab, así que los desfases guardados valen allí sin cambios.

## 2. Método / Method

1. **Recorte en alta resolución por zona** (`descargar_alta`): se lee por HTTP solo el trozo de la imagen original que cubre la zona + 300 m de margen, en bloques de 512 filas con reintentos, y se reproyecta en la PC a UTM 19N, **0,35 m/píxel**, bilineal (`<carpeta>/alta/<ZONA>/`).
2. **Alineación manual** (`ajustar`): el radar se arrastra con el mouse (o flechas, 1 m / 10 m) sobre el óptico *después*; ayudas: bordes del óptico en verde, mezcla con barra, magenta/verde, zoom con la rueda, «coincidencia de bordes» r (correlación de la magnitud de Sobel a ~2 m, tras suavizado de ~1,2 m para el speckle). Se guarda un **desfase constante por zona y escena** (ΔE, ΔN en m) sobre la imagen GEC **sin** corrección de relieve (`variante = "sin"`).
3. **Control de coherencia entre zonas**: el desfase de cada escena debe ser parecido en zonas vecinas (error de geolocalización sistemático de la GEC). Un valor fuera del rango de las vecinas se revisa.
4. **Productos finales en Colab** (D1a): `P("banda_x")` (`src/banda_x_final.py`) corre en Colab **los mismos scripts que en la PC** (`alinear_local.py descargar_alta` + `estadisticas_local.py`) con `alineacion_manual_local.json` → láminas `lamina_zonas_{crudo,clasificacion}`, Fig. 9 (`fig9_indices_banda_x`) y Tabla 3 (`03_resultados/banda_x/tabla3_banda_x`), idénticas a las de la PC. `ex.lote` / `indices_x` (método anterior de Colab) quedan solo como opción para comparar.

### Por qué así / Rationale
- La Umbra GEC está geocodificada al elipsoide, **sin corrección de relieve**: el desplazamiento depende de la altura y la geometría (100–250 m aquí). En ventanas de 700 m en la franja costera (relieve suave) un desfase constante por zona es suficiente; en laderas no lo sería.
- Las correcciones de relieve probadas en Colab (`dem`, `dem_inv`) dieron desfases contradictorios; por eso se usa la imagen sin corregir + desfase manual validado visualmente.
- Los edificios altos no coinciden del todo: en radar se inclinan hacia el satélite (*layover*). Es físico, no un error de alineación; se alinea con calles, espigones, pistas y edificios bajos.

## 3. Resultado (01-dic-2026) / Result

| Zona | Lat, lon | Ventana | Umbra 48° izq. ΔE, ΔN (m) | Umbra 27° der. ΔE, ΔN (m) |
|---|---|---|---|---|
| S1 | 10.608854, −67.008182 | 700 m | +153, −80 | −15, +105 ¹ |
| S2 | 10.609191, −67.013954 | 700 m | +177, −84 | −2, +105 |
| S3 | 10.611089, −67.019640 | 700 m | +195, −75 | +35, +120 |
| S4 | 10.607514, −67.023835 | 700 m | +175, −85 | +10, +107 |
| S5 (aeropuerto de Maiquetía; antes «AERO») | 10.601500, −67.003000 | 1100 m | +151, −86 | −40, +90 |

¹ El valor manual inicial (−310, −10) quedó fuera del rango de las zonas vecinas y con peor coincidencia (r = 0,086 vs 0,105); se reemplazó por el de las vecinas afinado automáticamente (±40 m). La alineación previa en Colab (27-nov) daba −60, +100, coherente con este valor.

Rangos: Umbra 48° ΔE +151…+195, ΔN −75…−86; Umbra 27° ΔE −40…+35, ΔN +90…+120 → error sistemático por escena, no ajustes al azar.
S1–S4 a 700 m (decisión final del autor; S1–S2 y S3–S4 se solapan unos 70 m: un edificio compartido se cuenta una sola vez). S5 a 1100 m: control de alineación con pistas rectas (decisión del autor, 01-dic).
**Excluidas:** la S5 antigua (lon −66,947) solo la cubre la Umbra 48°; S6 (lon −66,856) no la cubre ninguna de estas escenas.
Láminas (PC, misma alineación): `GUAIRA-SAR/05_documentacion/alineacion_local/lamina_zonas_crudo_{es,en}` (imágenes en crudo, visualización) y `lamina_zonas_clasificacion_{es,en}` (con la clase de daño de cada edificio), en png, pdf, eps y tiff; zona y tamaño a la izquierda, coordenadas geográficas en los ejes (lat./lon.), escala y norte.

## 4. Limitaciones para el artículo / Limitations
- **Radiometría**: la Umbra GEC abierta es amplitud de 8 bits, no σ⁰ calibrado → los dB son relativos dentro de cada escena; se comparan clases de daño dentro de la misma escena (textura, CV, fracción brillante/sombra), no valores absolutos entre escenas. σ⁰ calibrado requeriría el producto complejo (SICD); no se usó.
- **Sin interferometría en X**: las Umbra abiertas son solo posteriores al sismo y con geometrías distintas → no hay pares para fase/coherencia en banda X; la ventaja es tener dos ángulos de vista (48° y 27°).
- **Incertidumbre de registro**: `src/estadisticas_local.py` calcula, por zona y escena, la coincidencia sin mover y alineado y el desfase residual en 4 cuadrantes (RMSE, paso 5 m) → va en Métodos.

## 5. Repetir en otra PC / Reproduce on another PC

```bash
git clone https://github.com/jf-floresriera/SAR_multifrequency && cd SAR_multifrequency/src
# entorno con rasterio, pyproj, numpy, scipy, matplotlib (TkAgg), geopandas, scikit-image
python alinear_local.py descargar --carpeta <CARPETA>                 # recorte general a 1 m (opcional, para elegir zonas)
python alinear_local.py elegir AERO --carpeta <CARPETA>               # (opcional) nueva zona: clic + g
python alinear_local.py descargar_alta --carpeta <CARPETA>            # 0,35 m por zona (~2 min por zona)
python alinear_local.py ajustar S1 --carpeta <CARPETA>                # botones: Guardar · Cambiar Umbra · Cambiar modo · Guardar y siguiente
python alinear_local.py ajustar S5 --lado 1100 --carpeta <CARPETA>    # zona de 1100 m (descargar_alta S5 --lado 1000 basta: margen 1600 m)
python estadisticas_local.py --carpeta <CARPETA>                      # registro, índices X y pruebas (preliminar) + láminas
python estadisticas_local.py --carpeta <CARPETA> --solo-laminas       # solo las láminas crudo / clasificación (~1 min)
```
Salida: `<CARPETA>/alineacion_manual_local.json` → copiar a `GUAIRA-SAR/05_documentacion/` y correr **D1a** en el cuaderno maestro.
Las teclas valen en mayúscula o minúscula (con BLOQ MAYÚS «G» no guardaba antes del 01-dic). Cerrar con la X sin «Guardar» pierde los cambios (la terminal avisa).
