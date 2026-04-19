# Plan de Estudio — Machine Learning

> **Objetivo:** Dominar los modelos de Machine Learning desde fundamentos teóricos hasta implementación práctica con datos reales de Kaggle.
>
> **Prerequisito:** Conocimiento base de análisis de datos (pandas, numpy, visualización).
>
> **Leyenda:** ⬜ Pendiente · 🔄 En progreso · ✅ Completado · ⏸ Pausado

---

## Fase 0 — Fundamentos Transversales

Antes de empezar con los modelos, consolidar estos conceptos que aplican a todos.

| Estado | Tema                                                                      | Notebook         | Dataset | Descripción                                                  |
| ------ | ------------------------------------------------------------------------- | ---------------- | ------- | ------------------------------------------------------------ |
| ✅     | [Preprocesamiento](00_fundamentos/01_preprocesamiento/)                   | `notebook.ipynb` | Titanic | Nulos, encoding, escalado, outliers, transformaciones        |
| ✅     | [Train/Test Split](00_fundamentos/02_train_test_split/)                   | `notebook.ipynb` | Titanic | Cross-validation, estratificación, data leakage              |
| ✅     | [Métricas de Evaluación](00_fundamentos/03_metricas_evaluacion/)          | `notebook.ipynb` | Titanic | MSE, RMSE, MAE, R², Accuracy, Precision, Recall, F1, AUC-ROC |
| ✅     | [Overfitting / Underfitting](00_fundamentos/04_overfitting_underfitting/) | `notebook.ipynb` | Titanic | Bias-varianza, learning curves, validation curves            |
| ✅     | [Feature Engineering](00_fundamentos/05_feature_engineering/)             | `notebook.ipynb` | Titanic | Creación de variables, correlación, feature importance       |
| ✅     | [Pipelines con sklearn](00_fundamentos/06_pipelines_sklearn/)             | `notebook.ipynb` | Titanic | Pipeline, ColumnTransformer, GridSearchCV                    |

---

## Fase 1 — Aprendizaje Supervisado

> El modelo aprende de datos **etiquetados** (X → y conocida).
> Se divide en dos grandes grupos según el tipo de salida.

---

### 1.A Regresión — Predicción de Valores Continuos

| Estado | Modelo                                                                                       | Notebook         | Dataset Kaggle                                                                         | Conceptos Clave                                |
| ------ | -------------------------------------------------------------------------------------------- | ---------------- | -------------------------------------------------------------------------------------- | ---------------------------------------------- |
| ⬜     | [Regresión Lineal](01_supervisado/regresion/01_regresion_lineal/)                            | `notebook.ipynb` | [House Prices](https://www.kaggle.com/c/house-prices-advanced-regression-techniques)   | OLS, coeficientes, R², residuos                |
| ⬜     | [Regresión Polinomial](01_supervisado/regresion/02_regresion_polinomial/)                    | `notebook.ipynb` | [Car Price Prediction](https://www.kaggle.com/datasets/hellbuoy/car-price-prediction)  | PolynomialFeatures, overfitting                |
| ⬜     | [Ridge & Lasso](01_supervisado/regresion/03_ridge_lasso/)                                    | `notebook.ipynb` | [House Prices](https://www.kaggle.com/c/house-prices-advanced-regression-techniques)   | Regularización L1/L2, alpha, feature selection |
| ⬜     | [Decision Tree Regressor](01_supervisado/regresion/04_decision_tree_regressor/)              | `notebook.ipynb` | [Medical Cost](https://www.kaggle.com/datasets/mirichoi0218/insurance)                 | Depth, splitting criteria, pruning             |
| ⬜     | [Random Forest Regressor](01_supervisado/regresion/05_random_forest_regressor/)              | `notebook.ipynb` | [Bike Sharing](https://www.kaggle.com/datasets/lakshmi25npathi/bike-sharing-dataset)   | Bagging, n_estimators, feature importance      |
| ⬜     | [Gradient Boosting (XGBoost/LGBM)](01_supervisado/regresion/06_gradient_boosting_regressor/) | `notebook.ipynb` | [House Prices](https://www.kaggle.com/c/house-prices-advanced-regression-techniques)   | Boosting secuencial, learning rate, trees      |
| ⬜     | [SVR — Support Vector Regression](01_supervisado/regresion/07_svr/)                          | `notebook.ipynb` | [Energy Efficiency](https://www.kaggle.com/datasets/elikplim/eergy-efficiency-dataset) | Kernel trick, epsilon-tube, C, gamma           |

---

### 1.B Clasificación — Predicción de Categorías

| Estado | Modelo                                                                                          | Notebook         | Dataset Kaggle                                                                          | Conceptos Clave                                         |
| ------ | ----------------------------------------------------------------------------------------------- | ---------------- | --------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| ⬜     | [Regresión Logística](01_supervisado/clasificacion/01_regresion_logistica/)                     | `notebook.ipynb` | [Titanic](https://www.kaggle.com/c/titanic)                                             | Sigmoid, log-loss, umbral, probabilidades               |
| ⬜     | [KNN — K-Nearest Neighbors](01_supervisado/clasificacion/02_knn/)                               | `notebook.ipynb` | [Iris](https://www.kaggle.com/datasets/uciml/iris)                                      | Distancia euclidiana, k óptimo, curse of dimensionality |
| ⬜     | [Naive Bayes](01_supervisado/clasificacion/03_naive_bayes/)                                     | `notebook.ipynb` | [SMS Spam Detection](https://www.kaggle.com/datasets/uciml/sms-spam-collection-dataset) | Teorema de Bayes, independencia condicional             |
| ⬜     | [SVM — Support Vector Machine](01_supervisado/clasificacion/04_svm/)                            | `notebook.ipynb` | [Credit Card Fraud](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)            | Hiperplano, margen, kernel, C                           |
| ⬜     | [Decision Tree Classifier](01_supervisado/clasificacion/05_decision_tree_clasificador/)         | `notebook.ipynb` | [Heart Disease](https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset)      | Gini, entropy, información ganada                       |
| ⬜     | [Random Forest Classifier](01_supervisado/clasificacion/06_random_forest_clasificador/)         | `notebook.ipynb` | [Telco Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn)           | Ensemble, voting, OOB score                             |
| ⬜     | [Gradient Boosting Classifier](01_supervisado/clasificacion/07_gradient_boosting_clasificador/) | `notebook.ipynb` | [Bank Marketing](https://www.kaggle.com/datasets/henriqueyamahata/bank-marketing)       | XGBoost, LightGBM, CatBoost, early stopping             |
| ⬜     | [Redes Neuronales Básicas](01_supervisado/clasificacion/08_redes_neuronales_basicas/)           | `notebook.ipynb` | [MNIST Digits](https://www.kaggle.com/datasets/hojjatk/mnist-dataset)                   | MLP, activación, backprop, epochs                       |

---

## Fase 2 — Aprendizaje No Supervisado

> El modelo encuentra **patrones ocultos** en datos **sin etiquetas**.

---

### 2.A Clustering — Agrupamiento

| Estado | Modelo                                                                       | Notebook         | Dataset Kaggle                                                                                          | Conceptos Clave                               |
| ------ | ---------------------------------------------------------------------------- | ---------------- | ------------------------------------------------------------------------------------------------------- | --------------------------------------------- |
| ⬜     | [K-Means](02_no_supervisado/clustering/01_kmeans/)                           | `notebook.ipynb` | [Mall Customers](https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python) | Centroides, inercia, elbow method, silhouette |
| ⬜     | [DBSCAN](02_no_supervisado/clustering/02_dbscan/)                            | `notebook.ipynb` | [Wholesale Customers](https://www.kaggle.com/datasets/binovi/wholesale-customers-data-set)              | Densidad, eps, min_samples, ruido             |
| ⬜     | [Clustering Jerárquico](02_no_supervisado/clustering/03_jerarquico/)         | `notebook.ipynb` | [Mall Customers](https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python) | Dendrograma, linkage, agglomerative           |
| ⬜     | [Gaussian Mixture Models](02_no_supervisado/clustering/04_gaussian_mixture/) | `notebook.ipynb` | [Credit Card Dataset](https://www.kaggle.com/datasets/arjunbhasin2013/ccdata)                           | EM algorithm, distribuciones gaussianas, BIC  |

---

### 2.B Reducción de Dimensionalidad

| Estado | Modelo                                                                                           | Notebook         | Dataset Kaggle                                                                                | Conceptos Clave                              |
| ------ | ------------------------------------------------------------------------------------------------ | ---------------- | --------------------------------------------------------------------------------------------- | -------------------------------------------- |
| ⬜     | [PCA — Análisis de Componentes Principales](02_no_supervisado/reduccion_dimensionalidad/01_pca/) | `notebook.ipynb` | [Breast Cancer Wisconsin](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data) | Varianza explicada, eigenvectors, scree plot |
| ⬜     | [t-SNE](02_no_supervisado/reduccion_dimensionalidad/02_tsne/)                                    | `notebook.ipynb` | [MNIST Digits](https://www.kaggle.com/datasets/hojjatk/mnist-dataset)                         | Perplexity, visualización 2D/3D, no lineal   |
| ⬜     | [UMAP](02_no_supervisado/reduccion_dimensionalidad/03_umap/)                                     | `notebook.ipynb` | [Fashion MNIST](https://www.kaggle.com/datasets/zalando-research/fashionmnist)                | Topología, n_neighbors, min_dist             |

---

### 2.C Detección de Anomalías

| Estado | Modelo                                                                         | Notebook         | Dataset Kaggle                                                                              | Conceptos Clave                         |
| ------ | ------------------------------------------------------------------------------ | ---------------- | ------------------------------------------------------------------------------------------- | --------------------------------------- |
| ⬜     | [Isolation Forest](02_no_supervisado/deteccion_anomalias/01_isolation_forest/) | `notebook.ipynb` | [Credit Card Fraud](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)                | Aislamiento, contamination, path length |
| ⬜     | [One-Class SVM](02_no_supervisado/deteccion_anomalias/02_one_class_svm/)       | `notebook.ipynb` | [Network Intrusion](https://www.kaggle.com/datasets/sampadab17/network-intrusion-detection) | Frontera de decisión, nu, kernel        |

---

### 2.D Reglas de Asociación

| Estado | Modelo                                                         | Notebook         | Dataset Kaggle                                                        | Conceptos Clave                                |
| ------ | -------------------------------------------------------------- | ---------------- | --------------------------------------------------------------------- | ---------------------------------------------- |
| ⬜     | [Apriori](02_no_supervisado/reglas_asociacion/01_apriori/)     | `notebook.ipynb` | [Online Retail](https://www.kaggle.com/datasets/vijayuv/onlineretail) | Support, confidence, lift, itemsets frecuentes |
| ⬜     | [FP-Growth](02_no_supervisado/reglas_asociacion/02_fp_growth/) | `notebook.ipynb` | [Online Retail](https://www.kaggle.com/datasets/vijayuv/onlineretail) | FP-Tree, eficiencia vs Apriori                 |

---

## Fase 3 — Aprendizaje Semi-Supervisado

> Combina pocos datos **etiquetados** con muchos datos **sin etiquetar**.

| Estado | Modelo                                                         | Notebook         | Dataset Kaggle                                                                                | Conceptos Clave                              |
| ------ | -------------------------------------------------------------- | ---------------- | --------------------------------------------------------------------------------------------- | -------------------------------------------- |
| ⬜     | [Label Propagation](03_semi_supervisado/01_label_propagation/) | `notebook.ipynb` | [Breast Cancer Wisconsin](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data) | Grafo de similitud, propagación de etiquetas |
| ⬜     | [Self-Training](03_semi_supervisado/02_self_training/)         | `notebook.ipynb` | [Sentiment140](https://www.kaggle.com/datasets/kazanova/sentiment140)                         | Pseudo-etiquetas, umbral de confianza        |

---

## Fase 4 — Aprendizaje por Refuerzo

> Un **agente** aprende a tomar acciones en un entorno para maximizar **recompensas**.

| Estado | Modelo                                                             | Notebook         | Entorno              | Conceptos Clave                           |
| ------ | ------------------------------------------------------------------ | ---------------- | -------------------- | ----------------------------------------- |
| ⬜     | [Q-Learning](04_aprendizaje_refuerzo/01_q_learning/)               | `notebook.ipynb` | Gymnasium FrozenLake | Q-table, bellman equation, epsilon-greedy |
| ⬜     | [Deep Q-Network (DQN)](04_aprendizaje_refuerzo/02_deep_q_network/) | `notebook.ipynb` | Gymnasium CartPole   | Replay buffer, target network, política   |

---

## Fase 5 — Deep Learning

> Redes con múltiples capas que aprenden representaciones jerárquicas de los datos.

| Estado | Modelo                                                       | Notebook         | Dataset Kaggle                                                          | Conceptos Clave                                        |
| ------ | ------------------------------------------------------------ | ---------------- | ----------------------------------------------------------------------- | ------------------------------------------------------ |
| ⬜     | [ANN — Red Neuronal Artificial](05_deep_learning/01_ann/)    | `notebook.ipynb` | [Bank Churn](https://www.kaggle.com/datasets/shubh0799/churn-modelling) | Capas densas, activación, dropout, batch normalization |
| ⬜     | [CNN — Red Neuronal Convolucional](05_deep_learning/02_cnn/) | `notebook.ipynb` | [Dogs vs Cats](https://www.kaggle.com/c/dogs-vs-cats)                   | Convolución, pooling, feature maps, transfer learning  |
| ⬜     | [RNN / LSTM](05_deep_learning/03_rnn_lstm/)                  | `notebook.ipynb` | [Sentiment140](https://www.kaggle.com/datasets/kazanova/sentiment140)   | Secuencias temporales, vanishing gradient, gates       |
| ⬜     | [Transformers](05_deep_learning/04_transformers/)            | `notebook.ipynb` | [NLP Getting Started](https://www.kaggle.com/c/nlp-getting-started)     | Attention, BERT, fine-tuning, embeddings               |

---

## Progreso General

```
Fase 0 - Fundamentos:        ⬜⬜⬜⬜⬜⬜  0/6  ← EMPIEZA AQUÍ
Fase 1A - Regresión:         ⬜⬜⬜⬜⬜⬜⬜  0/7
Fase 1B - Clasificación:     ⬜⬜⬜⬜⬜⬜⬜⬜  0/8
Fase 2A - Clustering:        ⬜⬜⬜⬜  0/4
Fase 2B - Dim. Reduction:    ⬜⬜⬜  0/3
Fase 2C - Anomalías:         ⬜⬜  0/2
Fase 2D - Reglas Asoc.:      ⬜⬜  0/2
Fase 3 - Semi-supervisado:   ⬜⬜  0/2
Fase 4 - Refuerzo:           ⬜⬜  0/2
Fase 5 - Deep Learning:      ⬜⬜⬜⬜  0/4

TOTAL:  0 / 40 modelos completados
```

---

## Cómo usar este plan

1. Trabaja en orden — cada fase construye sobre la anterior.
2. Para cada modelo, abre el `notebook.ipynb` de la carpeta correspondiente.
3. Usa `utils/kaggle_setup.py` para descargar el dataset indicado.
4. Al completar un modelo, cambia ⬜ por ✅ en este archivo.
5. Anota dudas, observaciones o experimentos adicionales directamente en el notebook.
