# MA-Models — Repositorio de Aprendizaje en Machine Learning

Repositorio estructurado para aprender Machine Learning desde fundamentos de análisis de datos hasta modelos avanzados. Cada módulo incluye teoría, implementación práctica con datasets de Kaggle y métricas de evaluación.

## Stack Tecnológico

- **Lenguaje:** Python 3.10+
- **Notebooks:** Jupyter Notebook / JupyterLab
- **Datos:** Kaggle Datasets
- **Librerías principales:** scikit-learn, XGBoost, LightGBM, TensorFlow/PyTorch, pandas, numpy, matplotlib, seaborn

## Estructura del Repositorio

```
data-models/
├── STUDY_PLAN.md                   ← Plan de estudio con seguimiento
├── requirements.txt                ← Dependencias Python
├── utils/
│   ├── kaggle_setup.py             ← Configuración y descarga de Kaggle
│   └── template_notebook.ipynb    ← Plantilla base para todos los modelos
├── data/                           ← Datasets descargados (ignorados en git)
│
├── 01_supervisado/
│   ├── regresion/                  ← Predice valores continuos
│   └── clasificacion/              ← Predice categorías
│
├── 02_no_supervisado/
│   ├── clustering/                 ← Agrupa sin etiquetas
│   ├── reduccion_dimensionalidad/  ← Comprime representación
│   ├── deteccion_anomalias/        ← Detecta outliers
│   └── reglas_asociacion/          ← Patrones frecuentes
│
├── 03_semi_supervisado/            ← Pocos datos etiquetados
├── 04_aprendizaje_refuerzo/        ← Agente aprende por recompensas
└── 05_deep_learning/               ← Redes neuronales profundas
```

## Inicio Rápido

```bash
# 1. Crear entorno virtual
python -m venv .venv
source .venv/Scripts/activate   # Windows
# source .venv/bin/activate     # Linux/Mac

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar Kaggle API (requiere cuenta en kaggle.com)
# Descargar kaggle.json desde Account → API → Create New Token
# Colocarlo en: ~/.kaggle/kaggle.json

# 4. Abrir Jupyter
jupyter notebook
```

## Mapa de Aprendizaje

Ver [STUDY_PLAN.md](STUDY_PLAN.md) para el plan completo con estado de progreso.
