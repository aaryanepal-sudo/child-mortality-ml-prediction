# Predicting Under-Five Mortality Using Machine Learning

**Aarya Nepal | Advanced Data Analytics | HEC Lausanne | December 2026**

### 🎥 Watch the Recorded Presentation

[▶ Watch the Final Presentation ](https://drive.google.com/file/d/15W3Ln6aXx6f6Ko8U1YQsJUGhdJ66Aucm/view?usp=sharing)

## Project Overview

This project investigates whether nonlinear machine learning methods and socioeconomic indicators improve one-year-ahead predictions of under-five mortality in developing countries. Persistence, linear regression and random forests are compared using fixed-window and expanding-window evaluations, complemented by sensitivity analysis.

## Installation

Clone the repository, open the project directory and install the dependencies using Python 3.12:

```bash
pip install -r requirements.txt
```

## Reproduction

Open JupyterLab from the repository directory. Restart the kernel and run each notebook in the following order:

1. `01_get_data.ipynb` — Data acquisition
2. `02_clean.ipynb` — Data preparation
3. `03_models.ipynb` — Model estimation and evaluation
4. `04_evaluate_2024.ipynb` — 2024 evaluation
5. `05_rolling_evaluation.ipynb` — Expanding-window and sensitivity analysis

To reproduce the reported results using the supplied data snapshot, run notebooks 03–05. Fresh downloads may reflect subsequent data revisions.

## Runtime and Outputs

Estimated runtime: 10–20 minutes on CPU using UNIL Nuvolos (not formally timed).

The notebooks generate datasets, evaluation tables, predictions and figures in `data/`, `results/` and `figures/`.

## Data Source

[World Bank World Development Indicators](https://databank.worldbank.org/source/world-development-indicators), covering 127 developing countries over 2010–2023 and 113 countries in the 2024 evaluation. See the [data terms of use](https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets).

## Tools

Python, pandas, NumPy, scikit-learn, Matplotlib, JupyterLab, GitHub and Overleaf. ChatGPT (OpenAI) assisted with coding, debugging, methodological clarification and language editing.

## Recorded Presentation

The final recorded presentation  is available here:

[Watch the recorded presentation on Google Drive](https://drive.google.com/file/d/15W3Ln6aXx6f6Ko8U1YQsJUGhdJ66Aucm/view)
