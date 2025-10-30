"""Utility functions for genomic selection pipeline."""

import numpy as np
import random
import os


def set_seed(seed: int) -> None:
    """Set random seed for reproducibility across numpy and random."""
    random.seed(seed)
    np.random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)