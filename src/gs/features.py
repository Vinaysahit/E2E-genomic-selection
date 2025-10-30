"""Feature engineering routines.

This module provides functions to compute principal components (PCs) from
genotype matrices and to encode environment covariates.
"""

import pandas as pd
import numpy as np
from sklearn.decomposition import PCA


def compute_pcs(geno: pd.DataFrame, n_components: int = 10) -> pd.DataFrame:
    """Compute principal components from genotype matrix.

    Parameters
    ----------
    geno : pd.DataFrame
        Genotype matrix with individuals in rows and markers in columns.
    n_components : int
        Number of principal components to compute.

    Returns
    -------
    pd.DataFrame
        DataFrame of principal component scores.
    """
    pca = PCA(n_components=n_components)
    pcs = pca.fit_transform(geno.values)
    pcs_df = pd.DataFrame(pcs, index=geno.index, columns=[f"PC{i+1}" for i in range(n_components)])
    return pcs_df