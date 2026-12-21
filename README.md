# Predicting Under-Five Mortality Using Machine Learning

## Research Question

Do nonlinear machine learning methods and socioeconomic indicators improve
one-year-ahead predictions of under-five mortality in developing countries
beyond historical trends?

## Project Overview

This project compares persistence, linear regression, and random forest
models for predicting under-five mortality using World Bank data.

The objective is to determine whether nonlinear methods and socioeconomic
variables improve prediction beyond historical mortality trends.

## Data

Source: World Bank World Development Indicators.

The original dataset covers 127 developing countries from 2010 to 2023.

Variables:
- Under-five mortality (deaths per 1,000 live births)
- GDP per capita
- Basic sanitation access
- Electricity access
- Health expenditure per capita
- Urbanization

Female secondary education was collected but excluded from modelling
because of substantial missing data.

Original observations: 1,834
Cleaned observations: 1,704
Lagged modelling observations: 1,577

## Models

Five models are compared:

1. Persistence baseline
2. Linear regression using lagged mortality only
3. Linear regression using lagged mortality and socioeconomic predictors
4. Random forest using lagged mortality only
5. Random forest using lagged mortality and socioeconomic predictors

Training period: 2011-2019
Exploratory testing period: 2020-2023

Random forest hyperparameters were selected using a validation split
within the training period.

A separate retrospective evaluation predicts 2024 mortality for
113 matched countries using 2023 predictors.

## Main Results

2024 evaluation results (mean absolute error):

| Model | MAE |
| --- | ---: |
| Persistence | 1.266 |
| Linear regression - mortality only | 0.590 |
| Linear regression - all predictors | 0.677 |
| Random forest - mortality only | 0.730 |
| Random forest - all predictors | 0.803 |

The mortality-only linear regression model achieved the lowest MAE.

Adding socioeconomic indicators or using random forests did not improve
2024 MAE relative to the simpler linear mortality-only model.

## Project Structure

- 01_Child Mortality Data.ipynb: Original data collection and exploration
- 02_clean.ipynb: Cleaning and lag construction
- 03_models.ipynb: Model training and exploratory evaluation
- 04_evaluate_2024.ipynb: 2024 mortality data retrieval
- 05_reproducibility.ipynb: Reproducibility checks
- data/: Input and processed datasets
- figures/: Generated figures
- results/: Evaluation results and predictions
- requirements.txt: Python dependencies

## Reproducing the Analysis

Python version: 3.12.12

Install dependencies by running:

    python -m pip install -r requirements.txt

Start Jupyter from the project directory and run the notebooks
in numerical order.

The repository includes saved datasets, so model analysis does not
require downloading World Bank data again.

The original data collection notebook uses live World Bank API
requests, which may occasionally fail or return revised values.

## Limitations

The 2024 evaluation is retrospective rather than a real-time forecast.

The analysis evaluates predictive performance, not causal effects.

The sample is restricted to countries with available observations
for the required variables.

Unusual country-year observations, including Libya in 2024,
can strongly influence aggregate prediction errors.
