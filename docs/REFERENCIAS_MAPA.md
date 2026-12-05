# Datos de referencia de los mapas / Reference data for the maps

🇪🇸 Fuentes, coordenadas y licencias de las capas que aparecen en los mapas del artículo (Figs. 1, 2, 4, 6 y 10).
🇬🇧 Sources, coordinates and licences of the layers shown in the article maps (Figs. 1, 2, 4, 6 and 10).

## 1. Evento / Event (USGS)

| Sismo / Event | ID USGS | Hora de origen (UTC) / Origin time | Epicentro / Epicentre | Prof. / Depth |
|---|---|---|---|---|
| Mw 7,2 | `us6000t7zc` | 2026-06-24 22:04:31,8 | 10,371° N; 68,556° O | 10 km |
| Mw 7,5 | `us6000t7zp` | 2026-06-24 22:05:04,1 | 10,596° N; 67,221° O | 10 km |

🇪🇸 El segundo evento ocurrió 32 s después del primero; hora local = UTC − 4 h. 🇬🇧 The second event followed the first by 32 s; local time = UTC − 4 h.

## 2. Sitios de daño / Damage sites

Catia La Mar (10,6055; −67,0324) · Playa Grande/Urimare (10,6100; −67,0103) · La Guaira (10,6000; −66,9331) · Caraballeda (10,6122; −66,8519) · Tanaguarena (10,6150; −66,8200) · Naiguatá (10,6200; −66,7400).

## 3. Capas / Layers

| Capa / Layer | Fuente / Source | Licencia / Licence | Script |
|---|---|---|---|
| Límites ADM0–ADM2 / boundaries | geoBoundaries | CC BY 4.0 | `mapas_base.py` |
| Fallas activas / active faults | GEM Global Active Faults Database | CC BY-SA 4.0 | `mapas_base.py` |
| Vías, puertos, aeropuertos, costa / roads, ports, airports, coast | OpenStreetMap | ODbL | `mapas_base.py` |
| Epicentros / epicentres | USGS | dominio público / public domain | `mapas_base.py` |
| Cobertura del suelo / land cover | ESA WorldCover 2021 v200 | CC BY 4.0 | `coherencia_cobertura.py` (Fig. 7) |
| Óptico / optical | Vantor Open Data Program | CC BY-NC 4.0 (no se redistribuye / not redistributed) | `vantor_buscar.py`, `alinear_local.py` |
| Banda X / X-band | Umbra Open Data Program | CC BY 4.0 | `umbra_inventario.py`, `alinear_local.py` |

## 4. Productos de UCSD/Scripps / UCSD/Scripps products

🇪🇸 Desplazamientos LOS de NISAR (T162A, T061A, T054D, T126D; ionosfera corregida con las frecuencias A y B) y ALOS-2 ScanSAR (T040A, T134D, T135D; sin corrección ionosférica), procesados con GMTSAR. Se usan solo como comparación externa (suplemento). No declaran licencia ni DOI: se citan y **no se redistribuyen**.
🇬🇧 NISAR (ionosphere corrected with frequencies A and B) and ALOS-2 ScanSAR (no ionospheric correction) LOS displacements processed with GMTSAR. Used only as an external comparison (supplement). No licence or DOI is stated: they are cited and **not redistributed**.

> R. Garcia Gonzalez, M. Zebker, M. Brandin, B. Wu, Y. Magen, E. Tymofyeyeva, and D. Sandwell, "M7.5 Venezuela Earthquake: Line of sight displacement revealed by NISAR, ALOS-2 and Sentinel-1 Interferometry," https://topex.ucsd.edu/VNZ_7.5/index.html (last updated 14 August 2026).
