**[English](README.md) | [Español](README.es.md)**

# Login Anomaly Detector

A lightweight Python project that combines data analysis and cybersecurity fundamentals to flag suspicious login attempts from simulated access logs.

## Problem
Manual review of authentication logs is slow and error-prone. This script automates basic anomaly detection using clear, rule-based filters to identify high-risk access events.

## Detection Rules
A login record is flagged as **Suspicious** (`sospechoso = True`) if it meets any of the following conditions:
- More than **3 failed login attempts**
- Access occurring during early morning hours (**00:00 – 05:00**)
- Access from an unexpected country (outside **Colombia**)

## Tools & Libraries
- **Python**
- **Pandas** (data cleaning, rule filtering, CSV export)
- **Matplotlib** (summary visualization)

## Project Files
- `practica_pandas.py` — Main analysis and visualization script
- `logs_analizados.csv` — Output dataset with the generated alert column
- `grafico_accesos.png` — Bar chart comparing normal vs. suspicious logins

## Results Preview
![Login Summary Chart](grafico_accesos.png)

## How to Run
```bash
py -m pip install pandas matplotlib
py practica_pandas.py
