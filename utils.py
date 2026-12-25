"""Shared evaluation functions for mortality prediction."""

# AI assistance: ChatGPT (OpenAI) assisted with
# refactoring repeated evaluation code into this module.

import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


def compute_metrics(y_true, y_pred):
    """Calculate MAE, RMSE and R-squared."""
    return {
        "MAE": mean_absolute_error(y_true, y_pred),
        "RMSE": np.sqrt(mean_squared_error(y_true, y_pred)),
        "R2": r2_score(y_true, y_pred)
    }
