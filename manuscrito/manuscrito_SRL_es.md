<!-- Versión de trabajo en español. El envío a SRL es en inglés (manuscrito_SRL_en.md); mantener ambas sincronizadas.
     Borrador 01-dic-2026: Datos, Métodos y Resultados redactados con las cifras de los análisis (ver docs/notas_procesamiento.md).
     [VERIFICAR] = dato que hay que confirmar antes del envío. -->
# De la falla a la fachada: observaciones SAR multifrecuencia (bandas C, L y X) y ópticas de alta resolución del doblete sísmico del 24 de junio de 2026 en Venezuela, a lo largo de la costa de La Guaira

**Autores:** [Nombre 1]¹*, [Nombre 2]², … · ¹ [Afiliación] · * Autor de correspondencia: [correo]; [dirección postal]

**Conflictos de interés:** Los autores declaran no tener conflictos de interés. *(confirmar)*

## Resumen
*(≤ 300 palabras, un párrafo — se escribe al final)*

## Introducción
- Doblete Mw 7,2 + 7,5 del 24 de junio de 2026, sistema de fallas San Sebastián–Boconó, daños en La Guaira.
- Productos rápidos ya publicados (ESA, NASA/JPL NISAR, JAXA, USGS, Scripps/UCSD, LUZ GNSS+DInSAR).
- Vacío: ningún estudio combina bandas C, L y X y óptico de forma cuantitativa de la falla al edificio.
- Objetivos y estructura.

## Datos

### El evento
El 24 de junio de 2026 un doblete sísmico de rumbo afectó la costa central de Venezuela: un sismo Mw 7,2 a las 22:04:31 UTC con epicentro en 10,371° N, 68,556° O, seguido 33 s después por un Mw 7,5 a las 22:05:04 UTC en 10,596° N, 67,221° O, ambos a 10 km de profundidad según el Servicio Geológico de los Estados Unidos (USGS; ver Datos y recursos). El segundo evento se localizó frente a la costa del estado La Guaira, junto a la traza costa afuera de la falla de San Sebastián (Fig. 1), y los daños más graves se concentraron entre Catia La Mar y Caraballeda.

### Radar de apertura sintética
Usamos tres longitudes de onda de radar (Tabla 1; Fig. 2). En **banda C** (λ = 5,55 cm), dos pares cosísmicos de Sentinel-1 con 7 días de separación (18–25 de junio), uno ascendente (órbita 033) y uno descendente (órbita 025), procesados con el servicio HyP3 de la Alaska Satellite Facility (INSAR_GAMMA; Hogenson et al., 2020) a 40 m. En **banda L** (λ = 23,8 cm), los productos interferométricos geocodificados (GUNW) de NISAR de cuatro pasadas cosísmicas: 162A (13–25 de junio), 061A (18–30 de junio), 054D (17–29 de junio) y 126D (22 de junio–4 de julio), con 12 días de separación y entre 1 y 10 días posteriores al sismo. Para medir la pérdida de coherencia usamos además pares **previos** al sismo con la misma geometría: Sentinel-1 6–18 y 13–18 de junio, y NISAR 162A (1–13 de junio), 061A (6–18 de junio) y 126D (10–22 de junio). Como referencia externa en banda L incluimos en el suplemento los desplazamientos de ALOS-2 y NISAR procesados por Scripps Institution of Oceanography/UC San Diego (UCSD; ver Datos y recursos), que no han pasado revisión por pares y, en el caso de ALOS-2, no tienen corrección ionosférica.

En **banda X** (λ = 3,1 cm) usamos imágenes spotlight de Umbra del programa de datos abiertos (26 adquisiciones entre el 26 de junio y el 2 de julio; todas posteriores al sismo). Para el análisis por edificio seleccionamos las dos escenas que cubren la costa entre Catia La Mar y Caraballeda con geometrías complementarias: 30 de junio 16:11 UTC (órbita descendente, mirada a la izquierda, incidencia 48,4°, desviación de acimut [squint] 29°) y 2 de julio 03:52 UTC (ascendente, mirada a la derecha, incidencia 26,8°, squint 10°). Usamos el producto GEC (geocodificado al elipsoide, amplitud de 8 bits, 0,31 m de píxel); no existe en el catálogo abierto ningún par de Umbra con geometría repetida, por lo que la banda X no admite interferometría en este evento.

### Óptico y daño de referencia
Para interpretar el daño usamos dos imágenes ópticas de Vantor de acceso abierto: 21 de marzo de 2026 (antes del sismo; 0,42 m; 3 % de nubes) y 29 de junio de 2026 (después; 0,48 m) (ver Datos y recursos). El daño de referencia por edificio combina la clasificación del Equipo Humanitario de OpenStreetMap (HOTOSM) y el servicio de cartografía de emergencia Copernicus (activación EMSR884) en tres clases: destruido, dañado y sin daño. En la franja costera analizada hay 46 136 edificios: 415 destruidos, 5749 dañados y 39 972 sin daño. Esta referencia es en parte automática y contiene ruido de etiqueta, lo que tratamos como limitación.

## Métodos

### Armonización de la interferometría
Expresamos todos los desplazamientos en la línea de vista (LOS) en milímetros, con signo positivo hacia el satélite, y los llevamos a una grilla común de 0,0008° (≈ 88 m). Enmascaramos los píxeles con coherencia menor que 0,3 y excluimos el mar, por lo que las coberturas se informan sobre tierra. Cada producto se refirió a su campo lejano restando la mediana del LOS en los píxeles a más de 20 km de las fallas activas de la base GEM (Styron y Pagani, 2020). En NISAR restamos la pantalla ionosférica de división espectral que incluye el GUNW. El desenvolvimiento de fase lo realizó el proveedor sobre la escena completa; nuestros recortes son posteriores.

Al comparar nuestros productos NISAR con los de UCSD para el mismo par y pasada encontramos una franja de ≈ 8 km en el borde este de la pasada 162A (cuadro 7) con fase mal desenvuelta: allí la diferencia con UCSD es de −43 a −77 mm, frente a ≈ 0 mm a más de 10 km del borde. Enmascaramos 10 km de ese borde (criterio geométrico, independiente de UCSD). Tras la corrección, la costura entre las pasadas 162A y 061A bajó de 148 a 28 mm (RMS de la diferencia en el solape) y el acuerdo con UCSD es R² = 0,89–0,99 y RMSE = 17,5–42 mm según la pasada (Tabla S3).

Unimos los productos de la misma familia de sensor y la misma dirección de órbita en mosaicos, igualando el desfase con la mediana de la diferencia en el solape; nunca mezclamos sensores ni direcciones. Un mosaico se usa en las figuras solo si la dispersión de su costura (desviación absoluta mediana, MAD) es ≤ 40 mm; si no, se muestra el producto individual con mayor cobertura en tierra (caso de NISAR descendente). Las métricas se calcularon siempre en los productos individuales.

### Descomposición Este–Vertical
Con un producto ascendente y uno descendente en el mismo píxel resolvimos por mínimos cuadrados las componentes Este y Vertical en cada banda, suponiendo desplazamiento Norte nulo, como UCSD; la geometría polar de las órbitas casi no es sensible a la componente Norte. Comparamos la banda L con la C únicamente en los píxeles de tierra donde ambas tienen solución.

### Coherencia por cobertura del suelo
Para relacionar la coherencia con el terreno remuestreamos la clasificación ESA WorldCover 2021 a 10 m (Zanaga et al., 2022) a la grilla común (moda) y calculamos, por clase y por banda, la coherencia cosísmica completa, sin la máscara de 0,3, de los dos productos de Sentinel-1 y los cuatro de NISAR. Comparamos las bandas con el δ de Cliff (Cliff, 1993) y las clases con la prueba de Kruskal–Wallis (Kruskal y Wallis, 1952).

### Daño por pérdida de coherencia (bandas C y L)
Para cada pasada estimamos la pérdida de coherencia ΔCOH = coh_pre − coh_co entre el par previo y el par cosísmico de la misma geometría, y la muestreamos en cada edificio de referencia. Probamos si ΔCOH separa las clases de daño con Kruskal–Wallis y medimos el tamaño del efecto entre destruidos y sin daño con el δ de Cliff, con intervalos de confianza del 95 % por remuestreo (bootstrap; Efron, 1979), y con el área bajo la curva ROC (AUC = (δ + 1)/2).

### Daño con banda X: co-registro e índices por edificio
La Umbra GEC está geocodificada al elipsoide sin corrección de relieve, y en esta costa aparece desplazada 100–250 m respecto de las imágenes ópticas. Medimos ese desfase a mano en cinco ventanas, cuatro urbanas de 700 m (S1–S4) y una de 1100 m sobre el aeropuerto de Maiquetía (S5), arrastrando la imagen de radar sobre los bordes de la imagen óptica posterior en recortes de 0,35 m. Guardamos un desfase constante por ventana y escena. Los desfases son sistemáticos por escena: +151 a +195 m al este y −75 a −86 m al norte para la escena de 48°, y −40 a +35 m al este y +90 a +120 m al norte para la de 27°. El error residual del co-registro, medido como el desfase remanente en cuatro cuadrantes por correlación de bordes, es de ≈ 5 m en terreno plano (aeropuerto) y de 20–29 m en laderas urbanas (Tabla S6 [VERIFICAR numeración]); los edificios altos no coinciden del todo por la inversión del relieve (layover).

En cada edificio, ampliado 10 m alrededor de su huella, calculamos sobre la intensidad filtrada con un filtro de Lee de ≈ 2,5 m (Lee, 1980): la retrodispersión media y el percentil 90 (dB relativos, porque la GEC abierta es de 8 bits y no está calibrada), el coeficiente de variación local (CV), las fracciones de píxeles brillantes (> percentil 95 de la ventana) y en sombra (< percentil 10), y cuatro medidas de textura de la matriz de co-ocurrencia de niveles de gris (GLCM; Haralick et al., 1973). Comparamos las clases con Kruskal–Wallis, con el tamaño del efecto ε² (Tomczak y Tomczak, 2014) y con la corrección de Holm (1979) para comparaciones múltiples entre índices, y con el δ de Cliff (IC 95 % con 2000 remuestreos). Como análisis de sensibilidad repetimos todo sin aplicar el desfase.

### Daño frente a deformación y distancia a la falla
Para cada edificio calculamos la distancia a la falla activa más cercana y la magnitud del gradiente horizontal del LOS, |∇LOS| = [(∂LOS/∂x)² + (∂LOS/∂y)²]^½, en mm/km, como indicador de la deformación del terreno. El gradiente se calculó en cada pasada tras un suavizado gaussiano (σ = 1,5 píxeles) que ignora los huecos, y se combinó entre pasadas de la misma banda con la mediana (dos en banda C, cuatro en banda L); el gradiente no depende del desfase constante entre productos. Ajustamos regresiones logísticas del daño en función del logaritmo de la distancia y de los gradientes estandarizados, y evaluamos su capacidad predictiva con el AUC obtenido por validación cruzada espacial: bloques de 2 km × 2 km repartidos en cinco grupos, para no inflar el AUC por la autocorrelación espacial.

## Resultados

### Desplazamiento en bandas C y L
Las dos bandas registran el campo de desplazamiento cosísmico a lo largo de toda la costa (Figs. 3 y 4). En un perfil norte–sur a 66,95° O (Fig. 6), Sentinel-1 ascendente y NISAR descendente, que miran hacia el mismo lado en la dirección este–oeste, coinciden casi línea por línea entre 10,40° y 10,53° N, lo que constituye una validación cruzada independiente entre bandas. Los signos opuestos entre NISAR y Sentinel-1 (o ALOS-2) en la misma dirección de órbita se explican porque NISAR mira a la izquierda (Fig. 2c). La componente Este de banda L reproduce la de banda C (R² = 0,57; sesgo L − C = −104 mm; RMSE = 165 mm), pero la Vertical está mal resuelta (R² = 0,21; RMSE = 45 mm) en el 10,8 % de los píxeles de tierra donde ambas bandas tienen solución (Fig. 5; Tabla S3). Esto coincide con UCSD, que tampoco resuelve el Este y la Vertical con banda C.

### Coherencia por cobertura del suelo
La banda L conserva mucha más coherencia en la vegetación (Fig. 7). En bosque, el 60 % de los píxeles de banda L supera la coherencia de 0,3, frente al 28 % en banda C (δ de Cliff L − C = +0,39); en arbustal, 95 % frente a 71 % (δ = +0,43). En zonas urbanas y suelo desnudo la banda C es más coherente (δ = −0,40 y −0,37), lo que atribuimos a su separación temporal más corta (7 frente a 12 días). Las diferencias entre clases son significativas en ambas bandas (Kruskal–Wallis, p < 0,001).

### Daño por pérdida de coherencia
La pérdida de coherencia es mayor en los edificios destruidos en todas las pasadas (Fig. 8; Tabla 3). La banda L separa mejor el colapso: δ de Cliff de destruido frente a sin daño = 0,26–0,32 (AUC = 0,63–0,66), frente a 0,15–0,19 (AUC = 0,57–0,60) en banda C. Ninguna banda distingue bien los edificios dañados de los intactos (|δ| ≤ 0,05).

### Daño a escala de edificio en banda X
En las cinco ventanas co-registradas hay 1429 edificios de referencia (68 destruidos, 266 dañados y 1095 sin daño). Los edificios destruidos aparecen más homogéneos y con menos sombra que los intactos (Fig. 9; Tabla 3). En la escena de 27°, el CV local tiene δ = −0,40 (IC 95 %: −0,51 a −0,29; AUC = 0,70) y la fracción de sombra δ = −0,34 (−0,47 a −0,20; AUC = 0,67), ambos con p de Holm < 0,001. La escena de 48° muestra el mismo patrón, más débil: fracción de sombra δ = −0,22 (−0,36 a −0,06). **Sin co-registro, el resultado se invierte o desaparece:** el CV local de la escena de 27° pasa de −0,40 a +0,18 y la fracción de sombra de −0,34 a +0,34.

### Detección de daño por banda
Al reunir las tres bandas (Tabla 3), la capacidad para separar los edificios destruidos aumenta con la resolución y la longitud de onda adecuada: banda C 0,57–0,60, banda L 0,63–0,66 y banda X 0,67–0,70 (AUC de separación).

### Daño frente a deformación y distancia a la falla
Dentro de la franja costera, ni la distancia a la falla ni el gradiente de deformación explican qué edificios se dañaron (Fig. 10). La proporción de edificios dañados alcanza 15–16 % entre 1 y 2 km de la falla, frente a ≈ 9 % a menos de 1 km, y la de destruidos no supera el 1,5 % en ningún intervalo. Con validación cruzada espacial, el AUC es 0,47–0,53 para todos los modelos (distancia, gradiente en banda C, gradiente en banda L y sus combinaciones), es decir, equivalente al azar. La proporción dañada incluso disminuye donde el gradiente es mayor, lo que interpretamos como un sesgo de muestreo: los píxeles de las zonas más dañadas se decorrelan y quedan fuera de la máscara de coherencia.

## Discusión
- Qué resuelve cada banda: C (detalle, urbano, ventana corta), L (vegetación, relieve, campo de desplazamiento, mejor ΔCOH), X (fachada, textura por edificio, solo después del sismo).
- La deformación medible con InSAR no predice el daño por edificio (Fig. 10): dominan la sacudida, los efectos de sitio y la vulnerabilidad → para el daño se necesitan coherencia y banda X ("de la falla a la fachada").
- Importancia del co-registro en banda X (inversión del resultado sin alinear).
- Limitaciones: UCSD sin revisión por pares; ALOS-2 sin corrección ionosférica; NISAR provisional; ventanas temporales distintas (1–10 días tras el sismo); Vertical mal resuelta; Umbra GEC sin σ⁰ calibrado ni par previo; daño de referencia con ruido de etiqueta; rango corto de distancias a la falla.
- Implicaciones para la respuesta rápida.

## Conclusiones

## Datos y recursos (Data and Resources)
*(todas las URL con mes y año de último acceso)*
- Cita UCSD verificada: ver `docs/REFERENCIAS_MAPA.md` (confirmar el nombre «Yohai, Magen» antes del envío).

## Agradecimientos

## Referencias
*(por completar; citadas en el texto)* Cliff (1993) · Efron (1979) · Haralick et al. (1973) · Hogenson et al. (2020) · Holm (1979) · Kruskal y Wallis (1952) · Lee (1980) · Styron y Pagani (2020) · Tomczak y Tomczak (2014) · Zanaga et al. (2022)

## Pies de figura
*(borradores automáticos en `*_pie_es.txt`)*
