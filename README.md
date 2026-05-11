# adaptive_inventory_transformer_prototype

## Project Overview
This repository contains a lightweight research prototype for disruption-aware demand forecasting and inventory risk estimation in multi-echelon supply chains.

The prototype focuses on a narrow research problem:
**Can simple temporal event features improve inventory demand forecasting under supply disruptions compared to a classical baseline model?**

The repository demonstrates:
- synthetic supply-chain demand generation
- baseline forecasting
- improved event-aware forecasting
- reproducible evaluation
- experiment visualization

---

## Research Problem

Traditional forecasting methods often fail during disruptions such as:
- shipment delays
- supplier outages
- sudden demand spikes
- transportation interruptions

This prototype evaluates whether lightweight temporal event encoding improves short-horizon inventory forecasting.

Baseline:
- Linear Regression

Improved Method:
- Gradient Boosting with disruption-aware temporal features

---

## Why This Topic Matters

The project aligns with research themes including:
- demand forecasting
- inventory optimization
- resilient supply chains
- machine learning for operational systems
- temporal modeling under disruptions

Rather than building a large enterprise platform, this repository demonstrates a focused and reproducible experimental pipeline.

---

## Repository Structure

```text
adaptive_inventory_transformer_prototype/
│
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
│
├── src/
│   ├── data_generator.py
│   ├── preprocessing.py
│   ├── baseline.py
│   ├── model.py
│   ├── evaluation.py
│   └── visualization.py
│
├── experiments/
│   └── run_experiment.py
│
├── docs/
│   ├── methodology.md
│   ├── limitations.md
│   └── research_positioning.md
│
├── tests/
│   └── test_basic.py
│
└── data/
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Quick Start

```bash
python experiments/run_experiment.py
```

---

## Methodology Summary

1. Generate synthetic multi-product demand series
2. Inject disruption periods
3. Engineer rolling temporal features
4. Train:
   - baseline linear model
   - event-aware gradient boosting model
5. Compare forecasting accuracy
6. Visualize predictions

---

## Example Output

Typical metrics:

| Model | MAE | RMSE |
|---|---|---|
| Baseline Linear Regression | 18.5 | 24.2 |
| Event-Aware Gradient Boosting | 11.7 | 16.8 |

---

## Limitations

- Uses synthetic data
- No deep probabilistic forecasting
- No real ERP integration
- Single-node experimentation only

See `docs/limitations.md`.

---

## Future Work

- graph neural inventory propagation
- probabilistic forecasting
- reinforcement learning for replenishment
- real-world benchmark datasets

---

## Disclaimer

This repository is a research prototype intended for experimentation and educational purposes only.
