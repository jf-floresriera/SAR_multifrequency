<!-- Versión de trabajo en español. El envío a SRL es en inglés (manuscrito_SRL_en.md); mantener ambas sincronizadas.
     Borrador 01-dic-2026: Introducción, Datos, Métodos, Resultados, Discusión y Conclusiones redactados con las cifras de los análisis (ver docs/notas_procesamiento.md).
     [VERIFICAR] = dato que hay que confirmar antes del envío. -->
# De la falla a la fachada: observaciones SAR multifrecuencia (bandas C, L y X) y ópticas de alta resolución del doblete sísmico del 24 de junio de 2026 en Venezuela, a lo largo de la costa de La Guaira

**Autor:** Jesús Enrique Flores Riera¹* · ¹ Universidad Nacional de Colombia [VERIFICAR sede, facultad o departamento y ORCID] · * Autor de correspondencia: [correo]; [dirección postal]

**Conflictos de interés:** El autor declara no tener conflictos de interés.

## Resumen
El doblete sísmico de rumbo del 24 de junio de 2026 (Mw 7,2 y 7,5) en la costa central de Venezuela fue observado por radares de apertura sintética (SAR) en tres longitudes de onda y por imágenes ópticas submétricas, lo que permite comparar qué ve cada banda desde la falla hasta los edificios. Procesamos y armonizamos interferogramas cosísmicos de Sentinel-1 (banda C) y NISAR (banda L), estimamos la pérdida de coherencia con pares previos al sismo y co-registramos imágenes spotlight de Umbra (banda X) con imágenes ópticas a 0,35 m. Sentinel-1 ascendente y NISAR descendente coinciden casi línea por línea en un perfil costero, aunque la componente vertical queda mal resuelta (R² = 0,21). En bosque, la banda L conserva coherencia útil en el 60 % de los píxeles, frente al 28 % de la banda C. Con unos 55 000 edificios de referencia, la pérdida de coherencia separa el colapso mejor en banda L (área bajo la curva ROC, AUC = 0,63–0,66) que en banda C (0,57–0,60). En banda X, el coeficiente de variación local y la fracción de sombra separan los edificios destruidos con AUC de 0,67–0,70, pero solo tras corregir un desfase de 100–250 m de la imagen; sin co-registro el resultado se invierte. Dentro de la franja costera, ni la distancia a la falla ni el gradiente del desplazamiento predicen el daño (AUC = 0,47–0,53 con validación cruzada espacial). Estos resultados indican que la deformación medida por interferometría no basta para localizar el daño a escala de edificio, y sugieren combinar la coherencia en banda L para áreas amplias con radar de banda X co-registrado en los sectores críticos durante la respuesta rápida.

## Introducción
Los sismos de rumbo someros que rompen cerca de zonas urbanas costeras combinan dos problemas que la teledetección suele abordar por separado: medir la deformación del terreno a lo largo de la falla y localizar el daño en los edificios. La interferometría de radar de apertura sintética (InSAR) resuelve el primero con precisión milimétrica sobre cientos de kilómetros (Rosen et al., 2000) y, a través de la pérdida de coherencia entre pares de imágenes, ofrece además una primera aproximación al segundo (Fielding et al., 2005; Yun et al., 2015). La validación cuantitativa de estos mapas de daño sigue siendo un tema abierto (O'Donnell et al., 2025), y las secuencias recientes, como el doblete de Kahramanmaraş de 2023, han mostrado el valor de combinar varias geometrías de adquisición para separar eventos sucesivos (Tong et al., 2023).

La longitud de onda condiciona lo que cada sensor puede ver. La banda C, con revisitas cortas, pierde coherencia rápidamente en la vegetación, mientras que la banda L penetra el dosel y conserva la señal en terrenos boscosos y abruptos (Zebker y Villasenor, 1992; Seppi et al., 2022; Villarroya-Carpio et al., 2022), a costa de una mayor sensibilidad a la ionosfera, que debe corregirse (Gomba et al., 2016; Nagaoka et al., 2025). En el otro extremo, el radar de muy alta resolución en banda X resuelve edificios individuales y permite reconocer el colapso incluso con una sola imagen posterior al evento (Brunner et al., 2010; Wang et al., 2022; Macchiarulo et al., 2024), aunque su geolocalización y su radiometría requieren cuidado. Las revisiones del tema coinciden en que ningún sensor por sí solo cubre todas las escalas del problema (Dell'Acqua y Gamba, 2012; Plank, 2014; Ge et al., 2020; Rao et al., 2023).

El doblete sísmico del 24 de junio de 2026 en la costa central de Venezuela ofrece una oportunidad poco común para comparar estas escalas sobre un mismo evento. El sismo fue registrado en banda C por Sentinel-1, en banda L por NISAR y ALOS-2, y en banda X por imágenes spotlight de Umbra liberadas como datos abiertos, junto con imágenes ópticas submétricas anteriores y posteriores al sismo. Scripps Institution of Oceanography/UC San Diego publicó mapas rápidos del desplazamiento en la línea de vista (ver Datos y recursos), pero no conocemos un análisis que compare cuantitativamente las tres bandas desde la deformación de la falla hasta el daño de cada edificio.

En este trabajo abordamos tres preguntas: (1) cuánto difieren las bandas C y L al medir el desplazamiento cosísmico y por qué; (2) qué banda y qué observable detectan mejor el daño urbano; y (3) si el daño a escala de edificio se relaciona con la deformación medida por InSAR o con la distancia a la falla. Primero describimos los datos y la armonización del procesamiento, luego presentamos la comparación entre bandas, la detección de daño y la relación entre daño y deformación, y finalmente discutimos qué aporta cada banda a la respuesta rápida ante sismos.

## Datos

### El evento
El 24 de junio de 2026 un doblete sísmico de rumbo afectó la costa central de Venezuela: un sismo Mw 7,2 a las 22:04:31 UTC con epicentro en 10,371° N, 68,556° O, seguido 33 s después por un Mw 7,5 a las 22:05:04 UTC en 10,596° N, 67,221° O, ambos a 10 km de profundidad según el Servicio Geológico de los Estados Unidos (USGS; ver Datos y recursos). El segundo evento se localizó frente a la costa del estado La Guaira, junto a la traza costa afuera de la falla de San Sebastián (Fig. 1), y los daños más graves se concentraron entre Catia La Mar y Caraballeda.

### Radar de apertura sintética
Usamos tres longitudes de onda de radar (Tabla 1; Fig. 2). En banda C (λ = 5,55 cm), dos pares cosísmicos de Sentinel-1 con 7 días de separación (18–25 de junio), uno ascendente (órbita 033) y uno descendente (órbita 025), procesados con el servicio HyP3 de la Alaska Satellite Facility (INSAR_GAMMA; Hogenson et al., 2020) a 40 m. En banda L (λ = 23,8 cm), los productos interferométricos geocodificados (GUNW) de NISAR de cuatro pasadas cosísmicas: 162A (13–25 de junio), 061A (18–30 de junio), 054D (17–29 de junio) y 126D (22 de junio–4 de julio), con 12 días de separación y entre 1 y 10 días posteriores al sismo. Para medir la pérdida de coherencia usamos además pares previos al sismo con la misma geometría: Sentinel-1 6–18 y 13–18 de junio, y NISAR 162A (1–13 de junio), 061A (6–18 de junio) y 126D (10–22 de junio). Como referencia externa en banda L incluimos en el suplemento los desplazamientos de ALOS-2 y NISAR procesados por Scripps Institution of Oceanography/UC San Diego (UCSD; ver Datos y recursos), que no han pasado revisión por pares y, en el caso de ALOS-2, no tienen corrección ionosférica.

En banda X (λ = 3,1 cm) usamos imágenes spotlight de Umbra del programa de datos abiertos (26 adquisiciones entre el 26 de junio y el 2 de julio; todas posteriores al sismo). Para el análisis por edificio seleccionamos las dos escenas que cubren la costa entre Catia La Mar y Caraballeda con geometrías complementarias: 30 de junio 16:11 UTC (órbita descendente, mirada a la izquierda, incidencia 48,4°, desviación de acimut [squint] 29°) y 2 de julio 03:52 UTC (ascendente, mirada a la derecha, incidencia 26,8°, squint 10°). Usamos el producto GEC (geocodificado al elipsoide, amplitud de 8 bits, 0,31 m de píxel); no existe en el catálogo abierto ningún par de Umbra con geometría repetida, por lo que la banda X no admite interferometría en este evento.

### Óptico y daño de referencia
Para interpretar el daño usamos dos imágenes ópticas de Vantor de acceso abierto: 21 de marzo de 2026 (antes del sismo; 0,42 m; 3 % de nubes) y 29 de junio de 2026 (después; 0,48 m) (ver Datos y recursos). El daño de referencia por edificio combina la clasificación del Equipo Humanitario de OpenStreetMap (HOTOSM) y el servicio de cartografía de emergencia Copernicus (activación EMSR884) en tres clases: destruido, dañado y sin daño. La capa contiene 55 069 edificios en el área de estudio (484 destruidos, 8114 dañados y 46 471 sin daño); la franja costera usada para relacionar el daño con la deformación contiene 46 136 (415 destruidos, 5749 dañados y 39 972 sin daño). Esta referencia es en parte automática y contiene ruido de etiqueta, lo que tratamos como limitación.

## Métodos

### Armonización de la interferometría
Expresamos todos los desplazamientos en la línea de vista (LOS) en milímetros, con signo positivo hacia el satélite, y los llevamos a una grilla común de 0,0008° (≈ 88 m). Enmascaramos los píxeles con coherencia menor que 0,3 y excluimos el mar, por lo que las coberturas se informan sobre tierra. Cada producto se refirió a su campo lejano restando la mediana del LOS en los píxeles a más de 20 km de las fallas activas de la base GEM (Styron y Pagani, 2020), que para Venezuela recoge la cartografía de Audemard et al. (2000). En NISAR restamos la pantalla ionosférica estimada por división espectral (Gomba et al., 2016) que incluye el GUNW. El desenvolvimiento de fase lo realizó el proveedor sobre la escena completa; nuestros recortes son posteriores.

Al comparar nuestros productos NISAR con los de UCSD para el mismo par y pasada encontramos una franja de ≈ 8 km en el borde este de la pasada 162A (cuadro 7) con fase mal desenvuelta: allí la diferencia con UCSD es de −43 a −77 mm, frente a ≈ 0 mm a más de 10 km del borde. Enmascaramos 10 km de ese borde (criterio geométrico, independiente de UCSD). Tras la corrección, la costura entre las pasadas 162A y 061A bajó de 148 a 28 mm (RMS de la diferencia en el solape) y el acuerdo con UCSD es R² = 0,89–0,99 y RMSE = 17,5–42 mm según la pasada (Tabla S3).

Unimos los productos de la misma familia de sensor y la misma dirección de órbita en mosaicos, igualando el desfase con la mediana de la diferencia en el solape; nunca mezclamos sensores ni direcciones. Un mosaico se usa en las figuras solo si la dispersión de su costura (desviación absoluta mediana, MAD) es ≤ 40 mm; si no, se muestra el producto individual con mayor cobertura en tierra (caso de NISAR descendente). Las métricas se calcularon siempre en los productos individuales.

### Descomposición Este–Vertical
Con un producto ascendente y uno descendente en el mismo píxel resolvimos por mínimos cuadrados las componentes Este y Vertical en cada banda (Wright et al., 2004), suponiendo desplazamiento Norte nulo, como UCSD; la geometría polar de las órbitas casi no es sensible a la componente Norte. Comparamos la banda L con la C únicamente en los píxeles de tierra donde ambas tienen solución.

### Coherencia por cobertura del suelo
Para relacionar la coherencia con el terreno remuestreamos la clasificación ESA WorldCover 2021 a 10 m (Zanaga et al., 2022) a la grilla común (moda) y calculamos, por clase y por banda, la coherencia cosísmica completa, sin la máscara de 0,3, de los dos productos de Sentinel-1 y los cuatro de NISAR. Comparamos las bandas con el δ de Cliff (Cliff, 1993) y las clases con la prueba de Kruskal–Wallis (Kruskal y Wallis, 1952).

### Daño por pérdida de coherencia (bandas C y L)
Siguiendo los mapas de daño por pérdida de coherencia (Fielding et al., 2005; Yun et al., 2015), para cada pasada estimamos ΔCOH = coh_pre − coh_co entre el par previo y el par cosísmico de la misma geometría, y la muestreamos en cada edificio de referencia. Probamos si ΔCOH separa las clases de daño con Kruskal–Wallis y medimos el tamaño del efecto entre destruidos y sin daño con el δ de Cliff, con intervalos de confianza del 95 % por remuestreo (bootstrap; Efron, 1979), y con el área bajo la curva ROC (AUC = (δ + 1)/2).

### Daño con banda X: co-registro e índices por edificio
La Umbra GEC está geocodificada al elipsoide sin corrección de relieve, y en esta costa aparece desplazada 100–250 m respecto de las imágenes ópticas. Medimos ese desfase a mano en cinco ventanas, cuatro urbanas de 700 m (S1–S4) y una de 1100 m sobre el aeropuerto de Maiquetía (S5), arrastrando la imagen de radar sobre los bordes de la imagen óptica posterior en recortes de 0,35 m. Guardamos un desfase constante por ventana y escena; como control calculamos también la información mutua normalizada entre ambas imágenes (Studholme et al., 1999). Los desfases son sistemáticos por escena: +151 a +195 m al este y −75 a −86 m al norte para la escena de 48°, y −40 a +35 m al este y +90 a +120 m al norte para la de 27°. El error residual del co-registro, medido como el desfase remanente en cuatro cuadrantes por correlación de bordes, es de ≈ 5 m en terreno plano (aeropuerto) y de 20–29 m en laderas urbanas (Tabla S6); los edificios altos no coinciden del todo por la inversión del relieve (layover).

En cada edificio, ampliado 10 m alrededor de su huella, calculamos sobre la intensidad filtrada con un filtro de Lee de ≈ 2,5 m (Lee, 1980): la retrodispersión media y el percentil 90 (dB relativos, porque la GEC abierta es de 8 bits y no está calibrada), el coeficiente de variación local (CV), las fracciones de píxeles brillantes (> percentil 95 de la ventana) y en sombra (< percentil 10), y cuatro medidas de textura de la matriz de co-ocurrencia de niveles de gris (GLCM; Haralick et al., 1973). Comparamos las clases con Kruskal–Wallis, con el tamaño del efecto ε² (Tomczak y Tomczak, 2014) y con la corrección de Holm (1979) para comparaciones múltiples entre índices, y con el δ de Cliff (IC 95 % con 2000 remuestreos). Como análisis de sensibilidad repetimos todo sin aplicar el desfase.

### Daño frente a deformación y distancia a la falla
Para cada edificio calculamos la distancia a la falla activa más cercana y la magnitud del gradiente horizontal del LOS, |∇LOS| = [(∂LOS/∂x)² + (∂LOS/∂y)²]^½, en mm/km, como indicador de la deformación del terreno. El gradiente se calculó en cada pasada tras un suavizado gaussiano (σ = 1,5 píxeles) que ignora los huecos, y se combinó entre pasadas de la misma banda con la mediana (dos en banda C, cuatro en banda L); el gradiente no depende del desfase constante entre productos. Ajustamos regresiones logísticas del daño en función del logaritmo de la distancia y de los gradientes estandarizados, y evaluamos su capacidad predictiva con el AUC obtenido por validación cruzada espacial (Roberts et al., 2017): bloques de 2 km × 2 km repartidos en cinco grupos, para no inflar el AUC por la autocorrelación espacial.

## Resultados

### Desplazamiento en bandas C y L
Las dos bandas registran el campo de desplazamiento cosísmico a lo largo de toda la costa (Figs. 3 y 4). En un perfil norte–sur a 66,95° O (Fig. 6), Sentinel-1 ascendente y NISAR descendente, que miran hacia el mismo lado en la dirección este–oeste, coinciden casi línea por línea entre 10,40° y 10,53° N, lo que constituye una validación cruzada independiente entre bandas. Los signos opuestos entre NISAR y Sentinel-1 (o ALOS-2) en la misma dirección de órbita se explican porque NISAR mira a la izquierda (Fig. 2c). La componente Este de banda L reproduce la de banda C (R² = 0,57; sesgo L − C = −104 mm; RMSE = 165 mm), pero la Vertical está mal resuelta (R² = 0,21; RMSE = 45 mm) en el 10,8 % de los píxeles de tierra donde ambas bandas tienen solución (Fig. 5; Tabla S3). Esto coincide con UCSD, que tampoco resuelve el Este y la Vertical con banda C.

### Coherencia por cobertura del suelo
La banda L conserva mucha más coherencia en la vegetación (Fig. 7). En bosque, el 60 % de los píxeles de banda L supera la coherencia de 0,3, frente al 28 % en banda C (δ de Cliff L − C = +0,39); en arbustal, 95 % frente a 71 % (δ = +0,43). En zonas urbanas y suelo desnudo la banda C es más coherente (δ = −0,40 y −0,37), lo que atribuimos a su separación temporal más corta (7 frente a 12 días). Este contraste es el esperado por la decorrelación temporal y volumétrica, que afecta más a las longitudes de onda cortas en la vegetación (Zebker y Villasenor, 1992). Las diferencias entre clases son significativas en ambas bandas (Kruskal–Wallis, p < 0,001).

### Daño por pérdida de coherencia
La pérdida de coherencia es mayor en los edificios destruidos en todas las pasadas (Fig. 8; Tabla 3). La banda L separa mejor el colapso: δ de Cliff de destruido frente a sin daño = 0,26–0,32 (AUC = 0,63–0,66), frente a 0,15–0,19 (AUC = 0,57–0,60) en banda C. Ninguna banda distingue bien los edificios dañados de los intactos (|δ| ≤ 0,05).

### Daño a escala de edificio en banda X
En las cinco ventanas co-registradas hay 1429 edificios de referencia (68 destruidos, 266 dañados y 1095 sin daño). La comparación directa con las imágenes ópticas muestra que los colapsos visibles como escombros en la imagen posterior coinciden, una vez co-registrada la escena, con zonas de textura más uniforme en el radar (Fig. 9a; todas las ventanas en las Figs. S8 y S9). Los edificios destruidos aparecen más homogéneos y con menos sombra que los intactos (Fig. 9b; Tabla 3; los ocho índices en la Fig. S10 y la Tabla S5), en línea con la pérdida de los dobles rebotes y de la sombra que producen las fachadas en pie (Brunner et al., 2010). En la escena de 27°, el CV local tiene δ = −0,40 (IC 95 %: −0,51 a −0,29; AUC = 0,70) y la fracción de sombra δ = −0,34 (−0,47 a −0,20; AUC = 0,67), ambos con p de Holm < 0,001. La escena de 48° muestra el mismo patrón, más débil: fracción de sombra δ = −0,22 (−0,36 a −0,06). Sin co-registro, el resultado se invierte o desaparece: el CV local de la escena de 27° pasa de −0,40 a +0,18 y la fracción de sombra de −0,34 a +0,33 (Tabla S7).

### Detección de daño por banda
Al reunir las tres bandas (Tabla 3), la capacidad para separar los edificios destruidos aumenta con la resolución y la longitud de onda adecuada: banda C 0,57–0,60, banda L 0,63–0,66 y banda X 0,67–0,70 (AUC de separación).

### Daño frente a deformación y distancia a la falla
Dentro de la franja costera, ni la distancia a la falla ni el gradiente de deformación explican qué edificios se dañaron (Fig. 10). La proporción de edificios dañados alcanza 15–16 % entre 1 y 2 km de la falla, frente a ≈ 9 % a menos de 1 km, y la de destruidos no supera el 1,5 % en ningún intervalo. Con validación cruzada espacial, el AUC es 0,47–0,53 para todos los modelos (distancia, gradiente en banda C, gradiente en banda L y sus combinaciones), es decir, equivalente al azar. La proporción dañada incluso disminuye donde el gradiente es mayor, lo que interpretamos como un sesgo de muestreo: los píxeles de las zonas más dañadas se decorrelan y quedan fuera de la máscara de coherencia.

## Discusión
Las bandas C y L describen el mismo campo de desplazamiento cosísmico a lo largo de la costa, y el acuerdo casi exacto entre Sentinel-1 ascendente y NISAR descendente en el perfil de la Figura 6 es una validación independiente, porque ambos sensores difieren en longitud de onda, órbita y lado de mirada. Las diferencias aparecen al descomponer el movimiento: la componente Este es coherente entre bandas, pero la Vertical está mal resuelta con las geometrías y la cobertura común disponibles, un resultado que coincide con el de UCSD. Parte de las diferencias restantes puede deberse a que las ventanas incluyen entre 1 y 10 días posteriores al sismo, de modo que una fracción de la señal en banda L podría ser posísmica temprana.

La coherencia explica buena parte de lo que cada banda puede medir. En la vegetación la banda L conserva coherencia útil en el doble de píxeles que la banda C, como se espera por su mayor penetración (Seppi et al., 2022), mientras que en las zonas urbanas y el suelo desnudo la banda C, con una separación temporal más corta, es más coherente. Esta complementariedad tiene una consecuencia práctica: la banda L es preferible para el campo de desplazamiento en las laderas boscosas de la cordillera de la Costa, y la banda C para el detalle en los centros urbanos cuando la revisita es corta.

Para el daño, la pérdida de coherencia separa mejor el colapso en banda L que en banda C, pero ninguna de las dos distingue los edificios dañados de los intactos. A escala de edificio, la banda X aporta la mejor separación con índices simples de una sola fecha: los edificios destruidos pierden la sombra y la variabilidad que producen las fachadas en pie, en línea con trabajos que usan radar de muy alta resolución y aprendizaje automático para el mismo fin (Macchiarulo et al., 2024). La progresión del AUC de separación de la banda C a la L y a la X resume el argumento del artículo: lo que es suficiente para medir la falla no lo es para ver la fachada.

El co-registro de la banda X resultó crítico. La Umbra GEC estaba desplazada 100–250 m respecto de la imagen óptica, y sin corregir ese desfase los índices por edificio invierten su signo. La precisión de la geolocalización es una limitación conocida incluso en los sensores de banda C y L (Yunjun et al., 2022), y en los productos de muy alta resolución sin corrección de relieve el error supera el tamaño de los edificios. Recomendamos por ello informar siempre el desfase aplicado y un análisis de sensibilidad como el que presentamos.

La ausencia de relación entre el daño y la deformación (Fig. 10) debe interpretarse con cuidado. Dentro de la franja costera, a menos de unos 8 km de la falla, ni la distancia ni el gradiente del desplazamiento en la línea de vista predicen qué edificios se dañaron cuando el modelo se evalúa con validación cruzada espacial. Esto es coherente con que el daño responda sobre todo a la sacudida, a los efectos de sitio y a la vulnerabilidad de cada estructura, y no a la deformación estática de decenas de milímetros por kilómetro. Además, el rango de distancias es corto y las zonas más dañadas pierden coherencia y quedan fuera del cálculo del gradiente, por lo que el resultado no descarta una relación a escala regional.

Este análisis tiene limitaciones. Los productos de UCSD no han pasado revisión por pares y los de ALOS-2 carecen de corrección ionosférica; los productos de NISAR son provisionales; la componente Vertical está mal resuelta; la Umbra GEC abierta no está calibrada radiométricamente y no tiene una imagen previa con la misma geometría; y el daño de referencia es en parte automático, con ruido de etiqueta. Aun así, la combinación de coherencia en banda L para cubrir grandes áreas con radar de banda X dirigido a los sectores críticos, siempre con un co-registro verificado, ofrece una ruta práctica para la evaluación rápida de daño tras futuros sismos en la región.

## Conclusiones
Las bandas C y L registran de forma consistente el desplazamiento cosísmico del doblete de 2026 en la costa de La Guaira, y su acuerdo en el perfil costero constituye una validación cruzada independiente; la componente Vertical, en cambio, no queda bien resuelta con los datos disponibles. La banda L conserva coherencia en la vegetación donde la banda C la pierde, y separa mejor el colapso mediante la pérdida de coherencia. La banda X, con índices simples de una sola fecha, ofrece la mejor separación a escala de edificio, siempre que la imagen esté co-registrada. Finalmente, la deformación medida por InSAR no predice el daño edificio por edificio, lo que subraya la necesidad de observables propios del daño para pasar de la falla a la fachada.

## Datos y recursos (Data and Resources)
*(todas las URL con mes y año de último acceso)*
- Epicentros y magnitudes: USGS, Earthquake Hazards Program, eventos us6000t7zc y us6000t7zp, https://earthquake.usgs.gov (último acceso [mes] 2026).
- Sentinel-1 (Copernicus, ESA) procesado con HyP3 de la Alaska Satellite Facility (ASF), https://hyp3-docs.asf.alaska.edu; NISAR GUNW de NASA/ISRO distribuidos por ASF DAAC, https://search.asf.alaska.edu (último acceso [mes] 2026).
- Umbra Open Data Program, CC BY 4.0, https://umbra.space/open-data (último acceso [mes] 2026).
- Imágenes ópticas © 2026 Vantor (antes Maxar), Vantor Open Data Program, liberadas por la emergencia del sismo bajo licencia Creative Commons Atribución-NoComercial 4.0 (CC BY-NC 4.0; https://vantor-opendata.s3.amazonaws.com/LICENSE.TXT): escenas B160001100FF4510 (21 de marzo de 2026) y B140001100B5CA10 (29 de junio de 2026), https://vantor-opendata.s3.amazonaws.com/events/Venezuela-Earthquake-Jun-2026/ (último acceso diciembre de 2026).
- Daño de referencia: HOTOSM, https://www.hotosm.org, y Copernicus Emergency Management Service, activación EMSR884, https://emergency.copernicus.eu (último acceso [mes] 2026).
- Desplazamientos UCSD/Scripps (no revisados por pares): R. Garcia Gonzalez, M. Zebker, M. Brandin, B. Wu, Y. Magen, E. Tymofyeyeva y D. Sandwell, «M7.5 Venezuela Earthquake: Line of sight displacement revealed by NISAR, ALOS-2 and Sentinel-1 Interferometry», https://topex.ucsd.edu/VNZ_7.5/index.html (actualizado el 14 de agosto de 2026; último acceso [mes] 2026). [VERIFICAR el nombre «Y. Magen»]
- Fallas activas: GEM Global Active Faults Database, https://github.com/GEMScienceTools/gem-global-active-faults; cobertura del suelo: ESA WorldCover 2021 v200, https://esa-worldcover.org (último acceso [mes] 2026).
- Paletas de color científicas de Crameri (2018), aptas para daltónicos (Crameri et al., 2020).
- Código y cuaderno reproducible: https://github.com/jf-floresriera/SAR_multifrequency (DOI de Zenodo en la versión de envío).

## Material suplementario
El suplemento (archivo aparte) incluye: el desplazamiento en la línea de vista de los siete productos de UCSD (ALOS-2 y NISAR) en la región y en la costa (Figs. S1 y S2), las franjas, el desplazamiento y el perfil con los productos de UCSD (Figs. S3–S5), los mosaicos de NISAR tras recortar el borde de la pasada 162A (Fig. S6), la cronología de adquisiciones y pares usados (Fig. S7), las cinco ventanas de banda X sin y con la clasificación de daño (Figs. S8 y S9), los ocho índices de banda X por escena (Fig. S10), y las tablas de calidad por producto (Tabla S1), costuras de los mosaicos (Tabla S2), comparaciones entre bandas y con UCSD (Tabla S3), ΔCOH por pasada (Tabla S4), índices de banda X completos (Tabla S5), calidad del co-registro (Tabla S6), sensibilidad al co-registro (Tabla S7), distancia a la falla y gradientes LOS por clase de daño (Tabla S8) y regresiones logísticas (Tabla S9).

## Agradecimientos

## Referencias
*Formato APA 7 (pedido del autor). Para el envío a SRL se convierte al estilo de la SSA (mismas obras; cambia solo la puntuación y la abreviatura de revistas).*

Audemard, F. A., Machette, M. N., Cox, J. W., Dart, R. L., & Haller, K. M. (2000). *Map and database of Quaternary faults in Venezuela and its offshore regions* (Open-File Report 00-018). U.S. Geological Survey. https://doi.org/10.3133/ofr0018

Brunner, D., Lemoine, G., & Bruzzone, L. (2010). Earthquake damage assessment of buildings using VHR optical and SAR imagery. *IEEE Transactions on Geoscience and Remote Sensing, 48*(5), 2403–2420. https://doi.org/10.1109/TGRS.2009.2038274

Cliff, N. (1993). Dominance statistics: Ordinal analyses to answer ordinal questions. *Psychological Bulletin, 114*(3), 494–509. https://doi.org/10.1037/0033-2909.114.3.494

Crameri, F. (2018). *Scientific colour maps* [Software]. Zenodo. https://doi.org/10.5281/zenodo.1243862

Crameri, F., Shephard, G. E., & Heron, P. J. (2020). The misuse of colour in science communication. *Nature Communications, 11*, Artículo 5444. https://doi.org/10.1038/s41467-020-19160-7

Dell'Acqua, F., & Gamba, P. (2012). Remote sensing and earthquake damage assessment: Experiences, limits, and perspectives. *Proceedings of the IEEE, 100*(10), 2876–2890. https://doi.org/10.1109/JPROC.2012.2196404

Efron, B. (1979). Bootstrap methods: Another look at the jackknife. *The Annals of Statistics, 7*(1), 1–26. https://doi.org/10.1214/aos/1176344552

Fielding, E. J., Talebian, M., Rosen, P. A., Nazari, H., Jackson, J. A., Ghorashi, M., & Walker, R. (2005). Surface ruptures and building damage of the 2003 Bam, Iran, earthquake mapped by satellite synthetic aperture radar interferometric correlation. *Journal of Geophysical Research: Solid Earth, 110*(B3), B03302. https://doi.org/10.1029/2004JB003299

Ge, P., Gokon, H., & Meguro, K. (2020). A review on synthetic aperture radar-based building damage assessment in disasters. *Remote Sensing of Environment, 240*, Artículo 111693. https://doi.org/10.1016/j.rse.2020.111693

Gomba, G., Parizzi, A., De Zan, F., Eineder, M., & Bamler, R. (2016). Toward operational compensation of ionospheric effects in SAR interferograms: The split-spectrum method. *IEEE Transactions on Geoscience and Remote Sensing, 54*(3), 1446–1461. https://doi.org/10.1109/TGRS.2015.2481079

Haralick, R. M., Shanmugam, K., & Dinstein, I. (1973). Textural features for image classification. *IEEE Transactions on Systems, Man, and Cybernetics, SMC-3*(6), 610–621. https://doi.org/10.1109/TSMC.1973.4309314

Hogenson, K., Kristenson, H., Kennedy, J., Johnston, A., Rine, J., Logan, T., Zhu, J., Williams, F., Herrmann, J., Smale, J., & Meyer, F. (2020). *Hybrid Pluggable Processing Pipeline (HyP3): A cloud-native infrastructure for generic processing of SAR data* [Software]. Zenodo. https://doi.org/10.5281/zenodo.4646138

Holm, S. (1979). A simple sequentially rejective multiple test procedure. *Scandinavian Journal of Statistics, 6*(2), 65–70.

Kruskal, W. H., & Wallis, W. A. (1952). Use of ranks in one-criterion variance analysis. *Journal of the American Statistical Association, 47*(260), 583–621. https://doi.org/10.1080/01621459.1952.10483441

Lee, J.-S. (1980). Digital image enhancement and noise filtering by use of local statistics. *IEEE Transactions on Pattern Analysis and Machine Intelligence, PAMI-2*(2), 165–168. https://doi.org/10.1109/TPAMI.1980.4766994

Macchiarulo, V., Giardina, G., Milillo, P., Aktas, Y. D., & Whitworth, M. R. Z. (2024). Integrating post-event very high resolution SAR imagery and machine learning for building-level earthquake damage assessment. *Bulletin of Earthquake Engineering, 23*(12), 5021–5047. https://doi.org/10.1007/s10518-024-01877-1

Nagaoka, S., Takada, Y., & Morishita, Y. (2025). Improved application of the split-spectrum method to L-band interferograms for ionospheric phase mitigation: A practical recipe. *Earth, Planets and Space, 77*(1), Artículo 82. https://doi.org/10.1186/s40623-025-02206-9

O'Donnell, T. M., Zimmaro, P., Fielding, E. J., & Stewart, J. P. (2025). Quantitative validation of NASA ARIA damage proxy maps for detection of ground displacement from surface fault rupture from the 2019 Ridgecrest earthquake sequence. *Earthquake Spectra, 41*(5), 3273–3298. https://doi.org/10.1177/87552930251377727

Plank, S. (2014). Rapid damage assessment by means of multi-temporal SAR—A comprehensive review and outlook to Sentinel-1. *Remote Sensing, 6*(6), 4870–4906. https://doi.org/10.3390/rs6064870

Rao, A., Jung, J., Silva, V., Molinario, G., & Yun, S.-H. (2023). Earthquake building damage detection based on synthetic-aperture-radar imagery and machine learning. *Natural Hazards and Earth System Sciences, 23*(2), 789–807. https://doi.org/10.5194/nhess-23-789-2023

Roberts, D. R., Bahn, V., Ciuti, S., Boyce, M. S., Elith, J., Guillera-Arroita, G., Hauenstein, S., Lahoz-Monfort, J. J., Schröder, B., Thuiller, W., Warton, D. I., Wintle, B. A., Hartig, F., & Dormann, C. F. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography, 40*(8), 913–929. https://doi.org/10.1111/ecog.02881

Rosen, P. A., Hensley, S., Joughin, I. R., Li, F. K., Madsen, S. N., Rodríguez, E., & Goldstein, R. M. (2000). Synthetic aperture radar interferometry. *Proceedings of the IEEE, 88*(3), 333–382. https://doi.org/10.1109/5.838084

Seppi, S. A., López-Martinez, C., & Joseau, M. J. (2022). Assessment of L-band SAOCOM InSAR coherence and its comparison with C-band: A case study over managed forests in Argentina. *Remote Sensing, 14*(22), Artículo 5652. https://doi.org/10.3390/rs14225652

Studholme, C., Hill, D. L. G., & Hawkes, D. J. (1999). An overlap invariant entropy measure of 3D medical image alignment. *Pattern Recognition, 32*(1), 71–86. https://doi.org/10.1016/S0031-3203(98)00091-0

Styron, R., & Pagani, M. (2020). The GEM Global Active Faults Database. *Earthquake Spectra, 36*(1_suppl), 160–180. https://doi.org/10.1177/8755293020944182

Tomczak, M., & Tomczak, E. (2014). The need to report effect size estimates revisited: An overview of some recommended measures of effect size. *Trends in Sport Sciences, 1*(21), 19–25.

Tong, X., Wang, Y., & Chen, S. (2023). Coseismic deformation of the 2023 Türkiye earthquake doublet from Sentinel-1 InSAR and implications for earthquake hazard. *Seismological Research Letters, 95*(2A), 574–583. https://doi.org/10.1785/0220230282

Villarroya-Carpio, A., Lopez-Sanchez, J. M., & Engdahl, M. E. (2022). Sentinel-1 interferometric coherence as a vegetation index for agriculture. *Remote Sensing of Environment, 280*, Artículo 113208. https://doi.org/10.1016/j.rse.2022.113208

Wang, C., Zhang, Y., Xie, T., Guo, L., Chen, S., Li, J., & Shi, F. (2022). A detection method for collapsed buildings combining post-earthquake high-resolution optical and synthetic aperture radar images. *Remote Sensing, 14*(5), Artículo 1100. https://doi.org/10.3390/rs14051100

Wright, T. J., Parsons, B. E., & Lu, Z. (2004). Toward mapping surface deformation in three dimensions using InSAR. *Geophysical Research Letters, 31*(1), L01607. https://doi.org/10.1029/2003GL018827

Yun, S.-H., Hudnut, K., Owen, S., Webb, F., Simons, M., Sacco, P., Gurrola, E., Manipon, G., Liang, C., Fielding, E., Milillo, P., Hua, H., & Coletta, A. (2015). Rapid damage mapping for the 2015 Mw 7.8 Gorkha earthquake using synthetic aperture radar data from COSMO–SkyMed and ALOS-2 satellites. *Seismological Research Letters, 86*(6), 1549–1556. https://doi.org/10.1785/0220150152

Yunjun, Z., Fattahi, H., Pi, X., Rosen, P., Simons, M., Agram, P., & Aoki, Y. (2022). Range geolocation accuracy of C-/L-band SAR and its implications for operational stack coregistration. *IEEE Transactions on Geoscience and Remote Sensing, 60*, 1–19. https://doi.org/10.1109/TGRS.2022.3168509

Zanaga, D., Van De Kerchove, R., Daems, D., De Keersmaecker, W., Brockmann, C., Kirches, G., Wevers, J., Cartus, O., Santoro, M., Fritz, S., Lesiv, M., Herold, M., Tsendbazar, N.-E., Xu, P., Ramoino, F., & Arino, O. (2022). *ESA WorldCover 10 m 2021 v200* [Conjunto de datos]. Zenodo. https://doi.org/10.5281/zenodo.7254221

Zebker, H. A., & Villasenor, J. (1992). Decorrelation in interferometric radar echoes. *IEEE Transactions on Geoscience and Remote Sensing, 30*(5), 950–959. https://doi.org/10.1109/36.175330

## Pies de figura
**Figura 1.** Ubicación del doblete sísmico del 24 de junio de 2026. (a) Contexto en el norte de Sudamérica. (b) Región central de Venezuela con las fallas activas de la base GEM (Styron y Pagani, 2020) y los epicentros del USGS (Mw 7,2 y 7,5). (c) Costa de La Guaira con los sitios de daño y las poblaciones de referencia.

**Figura 2.** Datos utilizados. (a) Ubicación. (b) Huellas de Sentinel-1 (banda C), NISAR (banda L), ALOS-2 procesado por UCSD (banda L), las escenas spotlight de Umbra (banda X) y las imágenes ópticas Vantor, con ciudades de referencia y epicentros. (c) Rumbo de vuelo (flecha continua) y dirección de mirada (flecha discontinua) de cada sensor y geometría, con el ángulo de incidencia.

**Figura 3.** Franjas interferométricas cosísmicas en banda C (Sentinel-1) y banda L (NISAR) en las geometrías ascendente y descendente. Cada ciclo de color corresponde a media longitud de onda de desplazamiento en la línea de vista (28 mm en banda C y 119 mm en banda L). Paleta cíclica romaO (Crameri, 2018).

**Figura 4.** Desplazamiento cosísmico en la línea de vista (LOS, mm; positivo hacia el satélite) de Sentinel-1 y NISAR en las geometrías ascendente y descendente, con la misma escala (±400 mm) y contornos cada 100 mm (continuos positivos, discontinuos negativos). Paleta roma invertida, recortada al 5–95 %.

**Figura 5.** Componentes Este y Vertical del desplazamiento en banda C y banda L, obtenidas por mínimos cuadrados a partir de las geometrías ascendente y descendente suponiendo desplazamiento Norte nulo, y diferencia L − C en los píxeles de tierra comunes.

**Figura 6.** Perfil norte–sur del desplazamiento en la línea de vista a 66,95° O (mediana por intervalo de latitud). Sentinel-1 ascendente y NISAR descendente, que miran hacia el mismo lado en la dirección este–oeste, coinciden casi línea por línea entre 10,40° y 10,53° N.

**Figura 7.** Coherencia cosísmica por banda y cobertura del suelo (ESA WorldCover 2021). (a) Distribución de la coherencia en banda C (Sentinel-1, 7 días) y banda L (NISAR, 12 días) por clase, con el δ de Cliff L − C. (b) Porcentaje de píxeles con coherencia ≥ 0,3. La línea punteada en (a) marca el umbral de 0,3.

**Figura 8.** Pérdida de coherencia (ΔCOH = coherencia previa − coherencia cosísmica) en banda C y banda L. Mapas por pasada y distribución por clase de daño de los edificios de referencia, con el δ de Cliff y el AUC de destruidos frente a sin daño.

**Figura 9.** Daño a escala de edificio en banda X. (a) Ventanas S2 y S1 (700 × 700 m) en la imagen óptica Vantor antes (21 de marzo de 2026) y después del sismo (29 de junio de 2026) y en las escenas Umbra de 48° (30 de junio) y 27° (2 de julio), co-registradas con el desfase medido en cada ventana; contornos: edificios destruidos según HOTOSM y Copernicus EMS. (b) Distribución por clase de daño de los dos índices que más separan los edificios destruidos de los no dañados en cada escena, con el δ de Cliff (entre paréntesis, sin co-registro), el tamaño del efecto ε² y el valor p corregido por Holm. Cajas: intercuartil y mediana; bigotes: 1,5 veces el intercuartil. Imágenes ópticas © 2026 Vantor, Open Data Program, CC BY-NC 4.0; Umbra Open Data, CC BY 4.0.

**Figura 10.** Daño frente a deformación y distancia a la falla. (a) Gradiente horizontal del desplazamiento en la línea de vista en banda L (mediana de cuatro pasadas) con los edificios por clase de daño, la falla de San Sebastián (línea discontinua) y las poblaciones de referencia. (b) Porcentaje de edificios dañados y destruidos (clases excluyentes) por distancia a la falla, con intervalos de confianza de Wilson del 95 %. (c) Porcentaje de edificios con daño por intervalo de gradiente en banda C y L. (d) Curvas ROC de las regresiones logísticas con AUC por validación cruzada espacial (bloques de 2 km).
