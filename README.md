
# Predicting Under-Five Mortality Using Machine Learning

## Research Question

Do nonlinear machine learning methods and socioeconomic indicators improve one-year-ahead predictions of under-five mortality in developing countries beyond historical mortality trends?

## Project Overview

This project compares persistence, linear regression, and random forest models for predicting under-five mortality using World Bank data.

The objective is to determine whether nonlinear methods and socioeconomic indicators improve predictive accuracy beyond a simple model based on historical mortality.

## Data

**Source:** World Bank World Development Indicators (WDI).

The main dataset covers 127 developing countries from 2010 to 2023.

Variables include:
- Under-five mortality (deaths per 1,000 live births)
- GDP per capita
- Access to basic sanitation
- Access to electricity
- Health expenditure per capita
- Urbanization

Female secondary education was initially collected but excluded from modelling because of substantial missing data.

**Dataset sizes:**
- Original observations: 1,834
- Cleaned observations: 1,704
- Lagged modelling observations: 1,577

## Models

Five models are compared:

1. Persistence baseline
2. Linear regression using lagged mortality only
3. Linear regression using lagged mortality and socioeconomic predictors
4. Random forest using lagged mortality only
5. Random forest using lagged mortality and socioeconomic predictors

**Training period:** 2011–2019  
**Exploratory testing period:** 2020–2023

Random forest hyperparameters were selected using a chronological validation split within the training period.

A separate retrospective evaluation predicts 2024 mortality for 113 matched countries using 2023 predictors.

## Main Results

2024 evaluation results:

| Model | MAE |
|---|---:|
| Persistence baseline | 1.266 |
| Linear regression — mortality only | 0.590 |
| Linear regression — all predictors | 0.677 |
| Random forest — mortality only | 0.730 |
| Random forest — all predictors | 0.803 |

The mortality-only linear regression model achieved the lowest mean absolute error.

Adding socioeconomic indicators or using random forests did not improve 2024 MAE relative to this simpler linear model.

## Project Structure

- `01_get_data.ipynb`: World Bank data acquisition
- `02_clean.ipynb`: Data cleaning and preparation
- `03_models.ipynb`: Model training and evaluation
- `04_evaluate_2024.ipynb`: Retrospective 2024 evaluation
- `data/`: Input and processed datasets
- `figures/`: Generated figures
- `results/`: Evaluation results and predictions
- `requirements.txt`: Python dependencies
- `paper.pdf`: Research paper
- `.gitignore`: Excludes temporary files and checkpoints

## Reproducing the Analysis

**Python version:** 3.12.12

**Computing environment:** UNIL Nuvolos JupyterLab, using CPU-based computation.

### 1. Install dependencies

From the project directory, run:

```bash
python -m pip install -r requirements.txt
```

### 2. Run the notebooks

Open JupyterLab from the project directory and execute the notebooks in numerical order:

1. `01_get_data.ipynb` — Acquire World Bank data.
2. `02_clean.ipynb` — Prepare the cleaned datasets.
3. `03_models.ipynb` — Train models and generate evaluation results.
4. `04_evaluate_2024.ipynb` — Reproduce the 2024 evaluation.

For each notebook, select **Kernel → Restart Kernel and Run All Cells**.

The repository includes saved datasets, so the modelling and evaluation stages do not require downloading the historical data again.

The acquisition stage requires internet access to the World Bank API. API availability and subsequent data revisions may affect exact replication of newly downloaded datasets.

### 3. Expected outputs

The analysis produces cleaned and lagged datasets, model evaluation tables, country-level predictions, and diagnostic figures.

Outputs are stored in the `data/`, `results/`, and `figures/` directories.

### 4. Runtime

The analysis was developed and executed in UNIL Nuvolos JupyterLab.

Approximate total runtime: **[insert measured runtime]**. This depends on World Bank API response times and the computing environment.

## Limitations

The 2024 evaluation is retrospective rather than a real-time forecast.

The analysis evaluates predictive performance rather than causal relationships.

The sample is restricted to countries with available observations for the required variables.

Unusual country-year observations, including Libya in 2024, can substantially influence aggregate prediction errors.
