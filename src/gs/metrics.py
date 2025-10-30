"""Metrics computation for genomic selection pipeline.

This module defines functions to compute evaluation metrics such as Pearson
correlation, root mean squared error (RMSE), mean absolute error (MAE), and
bootstrap confidence intervals. These metrics are used to compare models
across different cross‑validation schemes.
"""

import numpy as np
from scipy.stats import pearsonr


def pearson_r(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Compute Pearson correlation coefficient between true and predicted values."""
    return pearsonr(y_true, y_pred)[0]


def rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Compute root mean squared error."""
    return float(np.sqrt(np.mean((y_true - y_pred) ** 2)))


def mae(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Compute mean absolute error."""
    return float(np.mean(np.abs(y_true - y_pred)))


def bootstrap_ci(metric_func, y_true: np.ndarray, y_pred: np.ndarray, n_boot: int = 1000, alpha: float = 0.05, random_state: int | None = None) -> tuple[float, float]:
    """Compute bootstrap confidence interval for a metric.

    Parameters
    ----------
    metric_func : callable
        Function that computes a scalar metric given true and predicted values.
    y_true : np.ndarray
        True values.
    y_pred : np.ndarray
        Predicted values.
    n_boot : int
        Number of bootstrap resamples.
    alpha : float
        Significance level; returns (alpha/2, 1-alpha/2) interval.
    random_state : int | None
        Random seed for reproducibility.

    Returns
    -------
    tuple[float, float]
        Lower and upper bounds of the confidence interval.
    """
    rng = np.random.RandomState(random_state)
    metrics = []
    n = len(y_true)
    for _ in range(n_boot):
        idx = rng.choice(n, size=n, replace=True)
        metrics.append(metric_func(y_true[idx], y_pred[idx]))
    lower = np.percentile(metrics, 100 * (alpha / 2))
    upper = np.percentile(metrics, 100 * (1 - alpha / 2))
    return float(lower), float(upper)