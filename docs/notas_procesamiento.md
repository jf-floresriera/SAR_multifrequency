# Bitácora de procesamiento / Processing log

🇪🇸 Registrar aquí cada decisión que afecte a los resultados, con fecha. Alimenta las secciones *Methods* y *Data and Resources* del artículo.  
🇬🇧 Record here, with date, every decision that affects the results. Feeds the *Methods* and *Data and Resources* sections of the manuscript.

| Fecha / Date | Decisión / Decision | Valor / Value | Justificación / Rationale |
|---|---|---|---|
| 2026-11-19 | Convención de signo LOS | + = acercamiento al satélite | Común a C, L y X; validar con GNSS CCS1 |
| 2026-11-19 | Umbral de coherencia | 0.30 | Enmascara mar, bosque denso y decorrelación cerca de la ruptura |
| 2026-11-19 | Grilla común | UTM 19N (EPSG:32619), 80 m | Resolución nativa de GUNW NISAR; S1 HyP3 a 40 m se remuestrea |
| 2026-11-19 | Descomposición | Este + Vertical, N ≈ 0 | GNSS CCS1: dN ≈ −1 cm (Arenas & Suárez, 2026) |
| 2026-11-19 | Sentinel-1 HyP3 | looks 10x2 (~40 m), look vectors | Necesario para E/U y para escala urbana |
| 2026-11-19 | NISAR GUNW cosísmicos | 061A, 162A, 126D (+054D) | Filtro: fecha_ref < sismo < fecha_sec y cobertura de La Guaira |
| 2026-11-19 | Umbra × Planet por sitios de daño / per damage site | 6 sitios, recorte 1 km, 0,5 m | Evita el colapso de memoria de Colab; centra el análisis donde hubo colapsos (Catia La Mar, Playa Grande, La Guaira, Caraballeda, Tanaguarena, Naiguatá) |
| 2026-11-19 | Índices Umbra / Umbra indices | Lee 5×5, CV local 9×9, multi-aspecto | Imagen única post-evento: textura y dependencia de la dirección de mirada distinguen edificios en pie de escombros |
| 2026-11-19 | Salidas bilingües / bilingual outputs | `_es` / `_en` | Figuras y tablas en español e inglés desde el origen / Figures and tables in Spanish and English from the source |
| 2026-11-19 | Registros / logs | `05_documentacion/logs` | Trazabilidad de cada ejecución y su versión de código / Traceability of each run and its code version |
| 2026-11-19 | Figuras formato SRL / SRL-style figures | sin título, (a)(b) fuera, 7.2 in, ≥ 6 pt, pies bilingües aparte | Guía de envío SRL / SRL submission guidelines |
| 2026-11-19 | Acercamiento automático / automatic zoom | máximo aclaramiento post-sismo (polvo/escombros), excluye mar | Zoom informativo en vez del centro / informative zoom instead of centre |
| 2026-11-19 | HyP3 duplicados / duplicates | 025D enviado 4 veces; se usa uno, resto a `_duplicados` | Evitar productos repetidos / avoid duplicate products |
| 2026-11-19 | Zonas de contraste / contrast zones | dañada = máx. edificios destruidos/dañados en 100 m; sana = 200–900 m, sin dañados a < 150 m | Comparar respuesta radar/óptica dañado vs sano / compare radar-optical response |
| 2026-11-19 | Acercamiento / zoom | 400 m (antes 300 m), escala 100 m | Mejor legibilidad / better legibility |
| 2026-11-19 | Daño HOTOSM: archivos usados / files used | `<zona>_damage_polygons.geojson` (fusión fAIr/Microsoft) + `venezuela_validated_damage.geojson`; zonas Catia La Mar, La Guaira, Caraballeda, Naiguatá, Carayaca; recorte a la costa de La Guaira | Evita duplicados y colapso de memoria; etiquetas xView2 (no-/minor-/major-damage, destroyed) / avoids duplicates and memory crash |
| 2026-11-26 | Anti-duplicados HyP3 / HyP3 anti-duplicates | clave = par de escenas + tipo (`src/registro_datos.py`) | Antes se comparaba el nombre; 033A (`Sismo_LaGuaira_S1_Path33`, 5-nov, INT80) habría sido reenviado y 025D se envió 4 veces. Ahora: 1º ZIP en Drive, 2º trabajo vigente con el mismo par, 3º recién enviar. `FORZAR_ENVIO=True` para repetir a propósito |
| 2026-11-26 | 033A a 80 m / 033A at 80 m | se usa INT80 ya descargado (no reenviar a 40 m) | La grilla común es 80 m; 40 m solo aporta si se analiza escala urbana con C |

| 2026-11-27 | Composición óptica / optical composition | antes Vantor 21-mar · después Vantor 29-jun · Umbra 48° izq. + 27° der. | Elegida por el autor; sitios S1–S4 (costa de Catia La Mar–Playa Grande) |
| 2026-11-27 | Desfase Umbra GEC ↔ óptico | 120–220 m, distinto por escena; la de 48° (squint 29°) además está deformada | Un desfase por ventana de ≤ 500–700 m; manual en S1: U1 +125/−80 m, U2 −60/+100 m |
| 2026-11-27 | Par pre-sísmico S-1 033A | FAILED en HyP3 | Probable poco solape entre los cortes S1D 13-jun y S1A 18-jun; diagnosticar antes de reenviar |
| 2026-11-28 | Alineación automática | busca ±60 m alrededor de un desfase de partida (manual o heredado del sitio más cercano con la misma escena), no alrededor de 0 | Con partida 0 nunca podía hallar 120–220 m; S2–S4 se habían dibujado sin desfase |
| 2026-11-28 | Óptico completo en Drive | `descargar_opticos.py`: todos los activos GeoTIFF de Vantor y Planet en la zona | Antes solo se leían ventanas por internet; CC BY-NC → solo Drive |

## Pendientes / To do
- [ ] Coordenadas exactas de CCS1 (ficha NGL / IGVSB)
- [ ] ALOS-2 ScanSAR L1.1: descargar (ASF/JAXA) y procesar con GMTSAR o ISCE2
- [ ] Planet: confirmar con la revista la compatibilidad CC BY-NC vs. acceso abierto CC-BY


| 2026-11-26 | **Ionosfera (banda L)** | `nisar_gunw_a_geotiff.py` resta la `ionospherePhaseScreen` del GUNW (división espectral, frecuencias A y B) y guarda `*_los_iono_m.tif`; `descomposicion_C_L.py` e `insar_metricas.py` la usan por defecto (`USAR_IONO=True`). Si falta, el título del mapa y la tabla dicen «SIN corr. iono.». ALOS-2 de UCSD NO está corregido (lo declaran los autores). Banda C: ionosfera despreciable, troposfera sin corregir (R² fase–elevación ≈ 0,25). | **Ionosphere (L-band):** NISAR GUNW ionosphere screen is subtracted and `*_los_iono_m.tif` saved; downstream scripts use it by default. If missing, the map title and table state "NO iono. corr.". UCSD ALOS-2 is NOT corrected (authors say so). C-band: ionosphere negligible, troposphere uncorrected. |

| 2026-11-28 | Redescarga del 025D | `hyp3_estado` y `descargas` comparan por par de escenas + resolución y miran también `_duplicados` | El duplicado movido se volvía a bajar (1 GB) en cada corrida |
| 2026-11-28 | Par pre-sísmico S-1 033A | ref **S1A 2026-06-06 (frame 30, 100 % solape)** → sec S1A 2026-06-18 (12 días) | El S1D del 13-jun vino partido (frames 1213/1218, 50–57 % de solape): GAMMA falló en el corregistro (offset_pwr: no points). Línea base 12 d (025D pre: 5 d; cosísmico: 7 d): declarar al comparar ΔCOH |
| 2026-11-28 | Vantor completo en Drive | 27 escenas, solo activo `visual` (RGB), 252 GB en `01_datos_crudos/vantor/` | Única banda publicada en el catálogo abierto; CC BY-NC → solo Drive |
| 2026-11-28 | Pauli / Freeman–Durden / Cloude–Pottier | **no aplicables** | Umbra, S-1 y NISAR GUNW son monopolarización (VV); en X se usan índices de una fecha (Lee, CV, fracciones brillante/sombra, GLCM) |
| 2026-11-28 | ΔCOH por edificio C vs L | L: δ destruido vs sin daño 0,25–0,32 (AUC 0,63–0,66); C: 0,15–0,19 (AUC 0,57–0,60); dañado ≈ sin daño (|δ|<0,05) | La coherencia detecta colapso, no daño moderado; declarar líneas base 5/7/12 d |
| 2026-11-28 | `git pull` automático | `comun.correr()` actualiza el repositorio antes de cada script | Una sesión de Colab abierta usó código viejo de Planet (404) |
| 2026-11-30 | **Componentes conexos NISAR** | `nisar_gunw_a_geotiff.py` conserva solo el componente conexo MAYOR (`NISAR_CC="mayor"`; `"ninguno"` lo desactiva) | Franja con nivel cambiado (n·2π) en el borde este de 162A F007 (−67,05 a −66,95): pasaba al mosaico ASC y a la Vertical L y L − C. UCSD no la tiene; propio vs UCSD 162A daba R² 0,69 (otros tracks ≈ 0,99) / keep the largest connected component |
| 2026-11-30 | Cuadrícula blanca ALOS-2 (UCSD) | `ucsd_los_a_geotiff.py` rellena celdas vacías interiores con la media 3×3 (≥ 4 vecinas válidas) | Puntos de UCSD (~500 m) sobre malla de 0,0008° dejaban filas/columnas vacías; no se extrapola fuera de la huella |
| 2026-11-30 | Banda de los mosaicos S-1 | `insar_metricas.py`: mosaico S-1 = banda C | Salía «Sentinel-1 mosaico (L)» en mapas, perfil y tablas |
| 2026-11-30 | Paletas | divergente **vik 15–85 %**, cíclica **romaO** (antes bam / bamO; Fig. 8 RdBu_r) | Lo que ya pedía `docs/ESTILO_FIGURAS.md`; aptas para daltónicos; pie: "colour map truncated 15–85 %" |
| 2026-11-30 | Figuras | LOS con contornos con signo cada 100 mm (`PASO_CONTORNO`); mosaico con escala común ±`LIM_MM` y leyenda sobre el mar; perfil = una línea por sensor/geometría y corte en la costa; Fig. 8 con eje Y común (−0,5 a 1,0) y edificios como punto/anillo negro | Legibilidad en gris (SRL opción 2) y comparación C vs L |
| 2026-11-30 | Tablas | mosaicos solo en Tabla S2; track S-1 desde el id HyP3 (9346/BC66 = 033A, 0B32/268C = 025D) | En Tablas 1, 2 y S1 aparecían mosaicos con banda, dirección y fuente erróneas y track S-1 = nan |
| 2026-11-30 | Alineación Umbra «fácil» | `ex.alinear_facil(...)`: 9 superposiciones (SAR magenta / óptico verde), clic en la más gris; elegir el centro reduce el paso 40 → 20 → 10 → 5 m; guarda en `alineacion_manual.json` (origen `manual-facil`) | Las barras de `alinear_manual` eran lentas y cansadoras; mismo formato → `lote`/`teselas` lo usan sin cambios |
| 2026-11-30 | Alineación en la PC | `src/alinear_local.py` (descargar / elegir / alinear / revisar): recorte de ~17 km² a 1 m de Vantor 21-mar y 29-jun + Umbra 30-jun 16:11:12 (48,4° izq.) y 2-jul 03:52:47 (26,8° der.) leído por HTTP; ventana 700 m; salida `alineacion_manual_local.json` con el mismo formato que Drive | Colab no permite una segunda sesión mientras corre la regeneración; recortes fuera del repositorio (Vantor CC BY-NC) |
| 2026-11-30 | **Propios en el texto, UCSD al suplemento** | `comparacion_modelos`: principal = Sentinel-1 + NISAR propios; `suplemento/comparacion_{modelos,franjas}_con_ucsd_*` con ALOS-2 (UCSD). Perfil principal solo propios; `suplemento/insar_perfil_comparable_con_ucsd_*`; `insar_comparable_ucsd_*` → `suplemento/` | Decisión del autor: el texto principal muestra solo procesamiento propio; los productos de otros autores (UCSD/Scripps) sirven de validación en el suplemento |
| 2026-11-30 | Variantes de figura para comparar | `PALETA_DIV` (vik por defecto; roma_r, bam, cork…) y `FIG_VARIANTE=<nombre>` → las figuras se guardan en `04_figuras/variantes/<nombre>/` sin sobrescribir las actuales | Probar roma_r (gradiente multicolor, apto para daltónicos) frente a la versión actual antes de decidir |
| 2026-12-01 | **Alineación Umbra en la PC (final)** | `alinear_local.py ajustar`: arrastrar el radar sobre el óptico (flechas 1/10 m, zoom con rueda, botones Guardar · Cambiar Umbra · Guardar y siguiente, teclas sin importar mayúsculas); `descargar_alta`: recorte 0,35 m por zona (lectura por bloques + reproyección local; la Umbra 27° viene «sur arriba»). Desfases S1–S4 + AERO en `docs/ALINEACION_LOCAL.md` | La elección entre 9 opciones no dejaba mover libremente; a 1 m se perdía detalle (Vantor 0,42–0,48 m, Umbra 0,31 m) |
| 2026-12-01 | S1 Umbra 27°: −310, −10 → **−15, +105** | Valor manual fuera del rango de S2–S4/AERO (ΔE −40…+35, ΔN +90…+120) y peor coincidencia de bordes (0,086 vs 0,105); se usa el de las vecinas afinado ±40 m (Colab 27-nov daba −60, +100) | Calce con una calle equivocada |
| 2026-12-01 | Zonas finales banda X = **S1–S4 + AERO** (700 m) | S5 fuera (solo Umbra 48°), S6 fuera (sin cobertura de estas escenas); AERO = control de alineación (pistas rectas) | Decisión del autor |
| 2026-12-01 | Umbra en dB **relativos** | GEC abierta = amplitud 8 bits, no σ⁰; índices comparan clases dentro de cada escena; sin InSAR en X (solo post-sismo, geometrías distintas) | Limitación declarada en Métodos/Discusión |
| 2026-12-01 | Cuaderno **2026-12-01.1**: sección **D1a** | Fusiona `alineacion_manual_local.json` → `alineacion_manual.json` (respaldo) y corre `ex.lote(SITIOS_FINAL, lados=(700,))` + `P("indices_x", UMBRAS=("umbra","umbra2"))` | La alineación se hace en PC y se aplica en la nube, reproducible |
| 2026-12-01 | **Zonas finales: S1–S4 a 500 m, S5 = aeropuerto a 1000 m** | «AERO» renombrada S5; la S5 antigua eliminada; `lado_m` guardado por zona en `alineacion_manual_local.json`; láminas `lamina_zonas_crudo` (visualización) y `lamina_zonas_clasificacion` (clase de daño) con zona y tamaño legibles, coordenadas, escala y norte; cuaderno 2026-12-01.2 (D1a: `lote` a 500 m y a 1000 m) | A 700 m S1–S2 y S3–S4 se solapaban; 500 m muestra más detalle; rótulo lateral anterior ilegible |
