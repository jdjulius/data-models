# Deep Learning — Aprendizaje Profundo

## Concepto

Redes neuronales con **múltiples capas ocultas** que aprenden representaciones jerárquicas de los datos. Cada capa aprende features de creciente abstracción: de píxeles → bordes → formas → objetos.

```
Input → [Capa 1] → [Capa 2] → ... → [Capa N] → Output
         features    features          features
         simples     medias             complejas
```

## Por qué Deep Learning

- Aprende features automáticamente (no requiere ingeniería de features manual).
- Escala con más datos y más cómputo.
- Estado del arte en visión, NLP, audio y juegos.

## Arquitecturas principales

| Arquitectura | Mejor para | Mecanismo clave |
|--------------|-----------|-----------------|
| **ANN / MLP** | Datos tabulares | Capas densas fully connected |
| **CNN** | Imágenes, señales 2D | Filtros convolucionales, pooling |
| **RNN / LSTM** | Secuencias, series de tiempo | Estado oculto recurrente, gates |
| **Transformers** | NLP, visión moderna | Self-attention, positional encoding |

## Stack tecnológico

- **TensorFlow / Keras** — API de alto nivel, ideal para aprendizaje
- **PyTorch** — Flexible, estándar en investigación

## Módulos

- [01_ann/](01_ann/) — Redes densas, clasificación y regresión básica
- [02_cnn/](02_cnn/) — Clasificación de imágenes
- [03_rnn_lstm/](03_rnn_lstm/) — Análisis de sentimientos, series de tiempo
- [04_transformers/](04_transformers/) — Fine-tuning de BERT para NLP
