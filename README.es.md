**[English](README.md) | [Español](README.es.md)**

# Detector de Inicios de Sesión Sospechosos

Un proyecto ligero en Python que combina análisis de datos y fundamentos de ciberseguridad para detectar intentos de inicio de sesión sospechosos a partir de registros (*logs*) simulados.

## Problema
Revisar manualmente registros de autenticación es lento y propenso a errores. Este script automatiza la detección básica de anomalías mediante filtros claros basados en reglas para identificar accesos de riesgo.

## Reglas de Detección
Un registro de inicio de sesión se marca como **Sospechoso** (`sospechoso = True`) si cumple cualquiera de las siguientes condiciones:
- Más de **3 intentos fallidos** de inicio de sesión
- Acceso realizado en horario de madrugada (**00:00 – 05:00**)
- Acceso desde un país inusual (fuera de **Colombia**)

## Herramientas y Librerías
- **Python**
- **Pandas** (limpieza de datos, filtrado por reglas y exportación a CSV)
- **Matplotlib** (visualización de resumen)

## Archivos del Proyecto
- `practica_pandas.py` — Script principal de análisis y visualización
- `logs_analizados.csv` — Dataset de salida con la columna de alerta generada
- `grafico_accesos.png` — Gráfico de barras que compara accesos normales vs. sospechosos

## Vista Previa de Resultados
![Gráfico de resumen de inicios de sesión](grafico_accesos.png)

## Cómo Ejecutarlo
```bash
py -m pip install pandas matplotlib
py practica_pandas.py
