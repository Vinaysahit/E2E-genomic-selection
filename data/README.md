# Data Directory

This directory contains raw, interim and processed data used in the genomic selection pipeline. The data are **not** committed to version control; instead, they are downloaded programmatically via the Breedbase API or from a mirrored public dataset.

## Structure

- `raw/`: the original downloaded files (e.g. CSV, VCF) from the source. Large files are git‑ignored.
- `interim/`: cleaned and merged datasets after basic quality control (e.g. filtering markers by minor allele frequency, imputation of missing genotypes).
- `processed/`: modelling matrices and prepared inputs used by scripts and notebooks.

## Data source

Describe the dataset used, including the crop, trait(s), number of individuals, number of markers, and environments (site‑year combinations). Provide a link to the source repository or API endpoint. Document any licences or terms of use.

## Cleaning steps

Summarise the data cleaning performed in `src/gs/clean.py`, including:

- Filtering markers by minor allele frequency and missingness thresholds.
- Imputing missing genotype calls via mean imputation.
- Aligning phenotype records with genotype matrices.

## Cached sample

To ensure continuous integration runs quickly, a small subsample (≈500 rows) of the dataset is provided in `raw/` along with a script to generate it. Do not commit full datasets.