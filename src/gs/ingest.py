"""Data ingestion routines for Breedbase datasets.

This module provides functions to download breeding data (phenotypes,
genotypes, environments) from public Breedbase instances such as
Cassavabase or Sweetpotatobase. It also defines a fallback to load a
small cached sample for continuous integration or offline use.

Note: Real API calls are not implemented here; users should modify
`download_dataset` to suit the chosen dataset.
"""

from pathlib import Path
import pandas as pd


def download_dataset(name: str, raw_dir: Path, interim_dir: Path) -> None:
    """Download and cache a dataset.

    Parameters
    ----------
    name : str
        Name of the dataset (e.g. "cassava", "sweetpotato").
    raw_dir : pathlib.Path
        Directory to store raw downloaded files.
    interim_dir : pathlib.Path
        Directory to store cleaned/interim files.

    This is a stub implementation that writes an empty CSV as a placeholder.
    """
    # For demonstration, create a tiny dummy dataset
    dummy = pd.DataFrame({
        "geno_1": [0, 1, 2],
        "geno_2": [2, 1, 0],
        "phenotype": [10.0, 12.5, 11.7],
        "environment": ["NY_2020", "NY_2021", "NY_2022"],
    })
    raw_file = raw_dir / f"{name}_sample.csv"
    dummy.to_csv(raw_file, index=False)
    # Copy to interim as a starting point for cleaning
    interim_file = interim_dir / f"{name}_interim.csv"
    dummy.to_csv(interim_file, index=False)
    print(f"Saved dummy dataset to {raw_file}")