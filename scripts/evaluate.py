"""Evaluate trained models and generate figures.

This script loads trained models and processed test folds, computes metrics
(Pearson r, RMSE, MAE), and generates calibration and residual plots. The
results are saved to the `reports` and `figures` directories.

Usage:

```
python scripts/evaluate.py
```

Actual evaluation logic should be implemented in `src/gs/metrics.py` and
visualisation in `notebooks/`.
"""

from pathlib import Path


def main() -> None:
    # Placeholder: Evaluate models on test data
    print("Evaluating models… (this is a placeholder)")
    Path("reports").mkdir(exist_ok=True)
    Path("figures").mkdir(exist_ok=True)


if __name__ == "__main__":
    main()