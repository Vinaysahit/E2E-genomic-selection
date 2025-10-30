"""Train baseline and genomic selection models.

This script loads processed datasets, fits baseline models (mean predictor,
OLS/Ridge), genomic BLUP models via kernel ridge regression, and boosting
models (XGBoost/LightGBM). Hyperparameters are tuned within cross‑validation.

Usage:

```
python scripts/train.py --config config.yaml
```

Model implementation is delegated to `src/gs/models.py`, and cross‑validation
schemes to `src/gs/cv.py`.
"""

import argparse
from gs import models, cv, metrics, utils
from pathlib import Path
import joblib


def main() -> None:
    # Placeholder: Load processed datasets
    # In practice, use functions from gs.features to prepare feature matrices
    print("Training models… (this is a placeholder)")
    # Save trained models to `models` directory
    Path("models").mkdir(exist_ok=True)
    # joblib.dump(...)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train GS models")
    # Add arguments as needed (config file, hyperparams, etc.)
    _ = parser.parse_args()
    main()