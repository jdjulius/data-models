# Clasificación — Predicción de Categorías

## Concepto

Los modelos de clasificación aprenden a asignar una **etiqueta o categoría** a cada observación. La variable objetivo es discreta: puede ser binaria (sí/no) o multiclase (varias categorías).

## Modelos en este módulo

| # | Modelo | Complejidad | Interpretabilidad | Dataset |
|---|--------|-------------|-------------------|---------|
| 01 | [Regresión Logística](01_regresion_logistica/) | Baja | Alta | Titanic |
| 02 | [KNN](02_knn/) | Baja | Media | Iris |
| 03 | [Naive Bayes](03_naive_bayes/) | Baja | Media | SMS Spam |
| 04 | [SVM](04_svm/) | Media | Baja | Credit Fraud |
| 05 | [Decision Tree](05_decision_tree_clasificador/) | Media | Alta | Heart Disease |
| 06 | [Random Forest](06_random_forest_clasificador/) | Alta | Media | Telco Churn |
| 07 | [Gradient Boosting](07_gradient_boosting_clasificador/) | Alta | Baja | Bank Marketing |
| 08 | [Red Neuronal Básica](08_redes_neuronales_basicas/) | Alta | Baja | MNIST |

## Camino de aprendizaje recomendado

```
Log. Logística → KNN → Naive Bayes → Decision Tree → SVM → Random Forest → Gradient Boosting → NN
```

## Clases desbalanceadas

Muchos problemas reales tienen clases muy desiguales (ej. fraude: 99% legítimo, 1% fraude).  
Estrategias: oversampling (SMOTE), undersampling, `class_weight='balanced'`, métricas F1/AUC-ROC.
