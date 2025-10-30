"""Kernel computations for genomic selection.

Includes functions to construct genomic relationship matrices (GRM) using the
VanRaden method and other kernels for kernel ridge regression.
"""

import numpy as np
import pandas as pd


def vanraden_grm(geno: pd.DataFrame) -> np.ndarray:
    """Compute the genomic relationship matrix using the VanRaden method.

    Parameters
    ----------
    geno : pd.DataFrame
        Genotype matrix with individuals in rows and markers in columns.

    Returns
    -------
    np.ndarray
        Genomic relationship matrix (GRM).
    """
    # Center genotype matrix
    M = geno.values
    p = M.mean(axis=0) / 2.0
    Z = M - 2 * p
    denom = 2 * np.sum(p * (1 - p))
    G = Z @ Z.T / denom
    return G