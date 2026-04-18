# Aprendizaje Supervisado

## Concepto

En el aprendizaje supervisado el modelo aprende una función `f(X) → y` a partir de pares **entrada-salida conocidos**. Durante el entrenamiento el algoritmo ajusta sus parámetros para minimizar el error entre sus predicciones y las etiquetas reales.

```
Datos etiquetados → Entrenamiento → Modelo → Predicciones sobre nuevos datos
```

## Cuándo usarlo

- Tienes un dataset con **variable objetivo (target) definida**.
- Quieres **predecir** el valor de esa variable para datos nuevos.
- Dispones de suficientes ejemplos etiquetados.

## Dos grandes familias

| Tipo | Variable objetivo | Ejemplos |
|------|-------------------|---------|
| **Regresión** | Continua (número real) | Precio de casa, temperatura, ventas |
| **Clasificación** | Discreta (categoría) | Spam/no spam, diagnóstico, churn |

## Módulos

- [regresion/](regresion/) — 7 modelos de predicción numérica
- [clasificacion/](clasificacion/) — 8 modelos de predicción categórica

## Métricas de evaluación

**Regresión**
- MSE / RMSE — penaliza errores grandes
- MAE — error absoluto medio
- R² — proporción de varianza explicada

**Clasificación**
- Accuracy — % de predicciones correctas
- Precision / Recall / F1 — especialmente útil con clases desbalanceadas
- AUC-ROC — capacidad discriminativa del modelo
- Matriz de confusión — distribución de TP, TN, FP, FN
