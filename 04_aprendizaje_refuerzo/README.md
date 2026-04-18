# Aprendizaje por Refuerzo (Reinforcement Learning)

## Concepto

Un **agente** aprende a tomar decisiones interactuando con un **entorno**. Recibe una **recompensa** (positiva o negativa) por cada acción y su objetivo es maximizar la recompensa acumulada a lo largo del tiempo.

```
Agente → Acción → Entorno → Estado + Recompensa → Agente (ciclo)
```

## Componentes fundamentales

| Componente | Descripción |
|------------|-------------|
| **Agente** | El que aprende y toma decisiones |
| **Entorno** | El mundo con el que interactúa |
| **Estado (s)** | Representación actual del entorno |
| **Acción (a)** | Lo que el agente puede hacer |
| **Recompensa (r)** | Señal de feedback del entorno |
| **Política (π)** | Estrategia del agente: s → a |
| **Valor (V/Q)** | Recompensa esperada a futuro |

## Cuándo usarlo

- Problemas de toma de decisiones secuenciales.
- No hay datos etiquetados pero sí una función de recompensa definible.
- El agente puede interactuar con un simulador.

## Módulos

- [01_q_learning/](01_q_learning/) — tabla Q discreta, entorno simple (FrozenLake)
- [02_deep_q_network/](02_deep_q_network/) — Q-learning con red neuronal (CartPole)
