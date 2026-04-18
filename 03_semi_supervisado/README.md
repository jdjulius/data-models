# Aprendizaje Semi-Supervisado

## Concepto

Combina una **pequeña cantidad de datos etiquetados** con una **gran cantidad de datos sin etiquetar**. Es el punto medio entre supervisado y no supervisado — aprovecha la estructura de los datos no etiquetados para mejorar la generalización del modelo cuando etiquetar es caro o lento.

```
Pocos datos etiquetados  ┐
                         ├→ Algoritmo semi-supervisado → Modelo mejorado
Muchos sin etiqueta      ┘
```

## Cuándo usarlo

- Tienes muchos datos pero etiquetar es costoso (ej. análisis médico, etiquetado manual).
- El modelo supervisado con solo datos etiquetados da resultados pobres.
- La estructura de los datos no etiquetados puede revelar patrones relevantes.

## Supuestos clave

| Supuesto | Descripción |
|----------|-------------|
| **Continuidad** | Puntos cercanos tienen la misma etiqueta |
| **Cluster** | Puntos en el mismo cluster comparten etiqueta |
| **Manifold** | Los datos yacen en una variedad de baja dimensión |

## Módulos

- [01_label_propagation/](01_label_propagation/) — propaga etiquetas por grafos de similitud
- [02_self_training/](02_self_training/) — el modelo etiqueta sus propias predicciones con alta confianza
