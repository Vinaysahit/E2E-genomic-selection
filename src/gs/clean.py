"""Data cleaning and quality control functions.

Functions here perform phenotype and genotype quality control such as
filtering markers by minor allele frequency (MAF) or missingness, imputing
missing genotypes, and aligning phenotype and genotype data frames.
"""

import pandas as pd
import numpy as np


def filter_markers(geno: pd.DataFrame, maf_threshold: float = 0.05, missing_threshold: float = 0.1) -> pd.DataFrame:
    """Filter genotype markers by minor allele frequency and missingness.

    Parameters
    ----------
    geno : pd.DataFrame
        Genotype matrix with individuals in rows and markers in columns.
    maf_threshold : float, optional
        Minimum minor allele frequency to retain a marker.
    missing_threshold : float, optional
        Maximum proportion of missing values allowed.

    Returns
    -------
    pd.DataFrame
        Filtered genotype matrix.
    """
    geno_filtered = geno.copy()
    # Remove markers with too many missing values
    missing_rate = geno_filtered.isna().mean()
    geno_filtered = geno_filtered.loc[:, missing_rate <= missing_threshold]
    # Compute allele frequencies (assume diploid codings 0/1/2)
    freqs = geno_filtered.apply(lambda col: col.mean() / 2.0, axis=0)
    maf = np.minimum(freqs, 1 - freqs)
    geno_filtered = geno_filtered.loc[:, maf >= maf_threshold]
    return geno_filtered


def impute_missing(geno: pd.DataFrame) -> pd.DataFrame:
    """Mean impute missing genotype values.

    Parameters
    ----------
    geno : pd.DataFrame
        Genotype matrix with individuals in rows and markers in columns.

    Returns
    -------
    pd.DataFrame
        Genotype matrix with missing values imputed.
    """
    geno_imputed = geno.copy()
    return geno_imputed.fillna(geno_imputed.mean())