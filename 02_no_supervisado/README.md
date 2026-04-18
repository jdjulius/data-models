# Aprendizaje No Supervisado

## Concepto

El modelo recibe datos **sin etiquetas** y busca encontrar **patrones, estructuras o representaciones** ocultas. No existe una "respuesta correcta" — el objetivo es descubrir la geometría intrínseca de los datos.

```
Datos sin etiquetar → Algoritmo → Estructura descubierta (grupos, componentes, reglas)
```

## Cuándo usarlo

- No tienes variable objetivo o etiquetarla es costoso.
- Quieres **explorar** los datos antes de modelar supervisado.
- Buscas comprender la estructura natural de los datos.
- Necesitas **reducir dimensionalidad** para visualización o eficiencia.

## Cuatro familias

| Familia | Pregunta que responde | Ejemplos de algoritmos |
|---------|-----------------------|------------------------|
| **Clustering** | ¿Qué grupos existen? | K-Means, DBSCAN, Jerárquico |
| **Reducción de Dimensionalidad** | ¿Cómo representar con menos variables? | PCA, t-SNE, UMAP |
| **Detección de Anomalías** | ¿Qué puntos son raros? | Isolation Forest, One-Class SVM |
| **Reglas de Asociación** | ¿Qué ocurre junto con qué? | Apriori, FP-Growth |

## Módulos

- [clustering/](clustering/) — 4 algoritmos de agrupamiento
- [reduccion_dimensionalidad/](reduccion_dimensionalidad/) — 3 métodos de compresión
- [deteccion_anomalias/](deteccion_anomalias/) — 2 detectores de outliers
- [reglas_asociacion/](reglas_asociacion/) — 2 algoritmos de market basket

## Métricas de evaluación

A diferencia del aprendizaje supervisado, no hay ground truth directo.

- **Silhouette Score** — qué tan separados están los clusters (−1 a 1)
- **Inercia (Within-cluster SSE)** — compactación interna de clusters
- **Davies-Bouldin Index** — separación entre clusters
- **Varianza explicada** — para PCA
- **Precision/Recall de anomalías** — cuando hay etiquetas de validación
