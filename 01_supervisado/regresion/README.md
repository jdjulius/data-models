# Regresión — Predicción de Valores Continuos

## Concepto

Los modelos de regresión aprenden a predecir un **número real** (precio, temperatura, ventas, etc.) a partir de variables de entrada. La variable objetivo es continua.

## Modelos en este módulo

| # | Modelo | Complejidad | Interpretabilidad | Dataset |
|---|--------|-------------|-------------------|---------|
| 01 | [Regresión Lineal](01_regresion_lineal/) | Baja | Alta | House Prices |
| 02 | [Regresión Polinomial](02_regresion_polinomial/) | Baja-Media | Media | Car Price |
| 03 | [Ridge & Lasso](03_ridge_lasso/) | Baja | Alta | House Prices |
| 04 | [Decision Tree Regressor](04_decision_tree_regressor/) | Media | Media | Medical Cost |
| 05 | [Random Forest Regressor](05_random_forest_regressor/) | Alta | Baja | Bike Sharing |
| 06 | [Gradient Boosting (XGBoost/LGBM)](06_gradient_boosting_regressor/) | Alta | Baja | House Prices |
| 07 | [SVR](07_svr/) | Media | Baja | Energy Efficiency |

## Camino de aprendizaje recomendado

```
Lineal → Polinomial → Ridge/Lasso → Decision Tree → Random Forest → Gradient Boosting → SVR
```

Cada modelo agrega una capa de complejidad sobre el anterior. Empieza siempre por el más simple como baseline.
