---
name: ML Learning Repository Structure
description: Estructura y propósito del repositorio data-models para aprendizaje de Machine Learning
type: project
---

Repositorio de aprendizaje de ML estructurado para ir de análisis de datos a modelos avanzados.

**Why:** Usuario tiene base en análisis de datos y quiere aprender ML sistemáticamente, cubriendo todos los paradigmas.

**How to apply:** Cada nuevo modelo sigue la misma estructura: carpeta numerada dentro de su categoría, notebook.ipynb usando template de utils/, datos de Kaggle via kaggle_setup.py.

Estructura:
- 01_supervisado/ → regresion/ + clasificacion/
- 02_no_supervisado/ → clustering/ + reduccion_dimensionalidad/ + deteccion_anomalias/ + reglas_asociacion/
- 03_semi_supervisado/
- 04_aprendizaje_refuerzo/
- 05_deep_learning/
- utils/ → kaggle_setup.py + template_notebook.ipynb
- data/ → ignorado en git, datasets de Kaggle
- STUDY_PLAN.md → tracking de 40 modelos con estado ⬜/🔄/✅

Stack: Python + scikit-learn, XGBoost, LightGBM, TensorFlow, PyTorch, pandas, numpy, matplotlib, seaborn.
Datos: exclusivamente Kaggle (kaggle API).
Primer notebook completo: 01_supervisado/regresion/01_regresion_lineal/notebook.ipynb con dataset House Prices.
