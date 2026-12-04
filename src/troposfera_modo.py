# -*- coding: utf-8 -*-
"""
Qué corrección troposférica usan los pasos de InSAR / Which tropospheric correction the InSAR steps use
=====================================================================================================
CORR_TROPO (variable del cuaderno, fijada en la celda 0):
  "gacos"    → *_los_gacos_m.tif (paso `gacos`, modelo ECMWF; ADOPTADA en el artículo, valor por defecto)
  "empirica" → *_los_tropo_m.tif (paso `tropo`, regresión fase–altura; solo prueba de sensibilidad)
  "ninguna"  → sin corrección troposférica (*_los_iono_m.tif en NISAR, *_los_m.tif en Sentinel-1)
Compatibilidad: USAR_TROPO=True sin CORR_TROPO equivale a "empirica".
Si el archivo corregido no existe, se usa el no corregido y se avisa.
"""
import os

SUFIJO = {"gacos": "_los_gacos_m.tif", "empirica": "_los_tropo_m.tif"}
CARPETA_DESCOMP = {"gacos": "", "empirica": "_tropo", "ninguna": "_sin_tropo"}   # sufijo de 02_procesados/descomposicion


def modo(g):
    m = g.get("CORR_TROPO")
    if m in ("gacos", "empirica", "ninguna"):
        return m
    if g.get("USAR_TROPO", False):
        return "empirica"
    return "gacos"


def ruta_corregida(pref, g, avisar=True):
    """Ruta del LOS con troposfera corregida según el modo, o None si el modo es «ninguna» o el archivo no existe."""
    m = modo(g)
    if m == "ninguna":
        return None
    r = pref + SUFIJO[m]
    if os.path.exists(r):
        return r
    if avisar:
        print(f"   [!] falta {os.path.basename(r)} (corra el paso {'gacos' if m == 'gacos' else 'tropo'}): se usa sin corrección troposférica")
    return None
