"""Cross‑validation utilities.

This module defines cross‑validation schemes specific to breeding data: a
within‑environment K‑fold split (stratified by environment labels) and a
leave‑one‑environment‑out (LOEO) split. These functions return lists of
train/test indices for use in model training and evaluation.
"""

from collections import defaultdict
from typing import List, Tuple, Sequence
import numpy as np
from sklearn.model_selection import KFold


def within_env_kfold(env_labels: Sequence[str], n_splits: int = 5, random_state: int | None = None) -> List[Tuple[np.ndarray, np.ndarray]]:
    """Stratified K‑fold split within each environment.

    Parameters
    ----------
    env_labels : Sequence[str]
        Environment labels for each sample.
    n_splits : int
        Number of folds.
    random_state : int | None
        Random seed for reproducibility.

    Returns
    -------
    List[Tuple[np.ndarray, np.ndarray]]
        List of (train_indices, test_indices) pairs.
    """
    # Group indices by environment
    env_to_indices: dict[str, list[int]] = defaultdict(list)
    for idx, env in enumerate(env_labels):
        env_to_indices[env].append(idx)

    folds: List[List[int]] = [ [] for _ in range(n_splits) ]
    # Distribute indices of each environment across folds
    rng = np.random.RandomState(random_state)
    for indices in env_to_indices.values():
        rng.shuffle(indices)
        for i, idx in enumerate(indices):
            folds[i % n_splits].append(idx)

    splits = []
    all_indices = set(range(len(env_labels)))
    for fold_indices in folds:
        test_idx = np.array(fold_indices)
        train_idx = np.array(sorted(list(all_indices - set(fold_indices))))
        splits.append((train_idx, test_idx))
    return splits


def leave_one_env_out(env_labels: Sequence[str]) -> List[Tuple[np.ndarray, np.ndarray]]:
    """Leave‑one‑environment‑out cross‑validation.

    Parameters
    ----------
    env_labels : Sequence[str]
        Environment labels for each sample.

    Returns
    -------
    List[Tuple[np.ndarray, np.ndarray]]
        List of (train_indices, test_indices) pairs where each unique
        environment is left out once as the test set.
    """
    splits = []
    envs = set(env_labels)
    label_to_indices: dict[str, list[int]] = defaultdict(list)
    for idx, env in enumerate(env_labels):
        label_to_indices[env].append(idx)

    all_indices = set(range(len(env_labels)))
    for env in envs:
        test_idx = np.array(label_to_indices[env])
        train_idx = np.array(sorted(list(all_indices - set(test_idx))))
        splits.append((train_idx, test_idx))
    return splits