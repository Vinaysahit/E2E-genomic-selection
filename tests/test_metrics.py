"""Unit tests for gs.metrics module."""

import numpy as np
from gs import metrics


def test_pearson_r_perfect() -> None:
    y = np.array([1, 2, 3, 4, 5])
    assert metrics.pearson_r(y, y) == 1.0


def test_rmse_zero() -> None:
    y = np.array([1, 2, 3])
    y_pred = np.array([1, 2, 3])
    assert metrics.rmse(y, y_pred) == 0.0


def test_mae_zero() -> None:
    y = np.array([1.5, 2.5])
    y_pred = np.array([1.5, 2.5])
    assert metrics.mae(y, y_pred) == 0.0