# Genomic Selection Pipeline

> **From field phenotypes to predictions: a reproducible GS pipeline for plant breeding.**

This repository demonstrates an end‑to‑end genomic selection (GS) pipeline using an open plant breeding dataset from a public **Breedbase** instance. The goal is to take raw phenotype, genotype and environmental data, build baseline and genomic models, evaluate them under realistic cross‑validation schemes, and summarise results in a concise report. The project is designed to be reproducible and admissions‑friendly for the Cornell MPS in Plant Breeding & Genetics.

## Problem statement

Modern plant breeding generates vast genomic and phenotypic datasets, but converting these raw data into robust predictions remains challenging. Genomic selection uses genome‑wide marker effects to predict breeding values before expensive field trials. We implement a pipeline that:

- **Ingests a real breeding dataset** (phenotypes, genotypes and environment labels) from a public `-base` (e.g. Cassavabase, Sweetpotatobase).
- **Cleans and prepares** markers (filtering by minor allele frequency and missingness) and phenotypes.
- **Builds baseline models** (mean predictor, OLS/Ridge) and genomic models (GBLUP via kernel ridge regression) alongside a tree‑based comparator (XGBoost or LightGBM).
- **Evaluates models** under two cross‑validation schemes: within‑environment k‑fold and leave‑one‑environment‑out (LOEO).
- **Reports metrics** such as Pearson’s correlation, RMSE, MAE, and calibration plots.

## Data description

We use one open crop dataset containing:

| Type        | Description                                 |
|------------|----------------------------------------------|
| **Phenotypes** | Primary trait of interest (e.g. yield).      |
| **Genotypes**  | SNP marker matrix or imputed genotype calls. |
| **Environment**| Site and year labels for each observation.  |

Data are downloaded via the Breedbase API or from a mirrored open dataset. For reproducibility, a small sample (∼500 lines) is cached in `data/raw/` to ensure CI can run quickly. See `data/README.md` for detailed provenance and cleaning steps.

## Methods

- **Baselines:** mean trait value; ordinary least squares (OLS) and Ridge regression on either full marker matrices or principal components.
- **GBLUP/KRR:** build a genomic relationship matrix (VanRaden method), handle missing data via mean imputation, and solve via kernel ridge regression with λ tuned via cross‑validation.
- **Tree/boosting comparator:** XGBoost or LightGBM using marker principal components and environment covariates.
- **Cross‑validation:**
  - *Within‑environment K‑fold* (stratified by environment).
  - *Leave‑one‑environment‑out (LOEO)* to emulate predicting unseen site‑year combinations.
- **Metrics:** Pearson correlation, RMSE, MAE, bootstrap confidence intervals; calibration and residual plots.

## How to run

1. **Clone and set up the environment**:

   ```bash
   git clone https://github.com/your‑username/genomic‑selection‑pipeline.git
   cd genomic‑selection‑pipeline
   # create conda environment
   conda env create -f environment.yml
   conda activate gspipeline
   ```

2. **Fetch data**:

   ```bash
   make data  # downloads and caches the dataset
   ```

3. **Train models**:

   ```bash
   make train  # trains baselines, GBLUP and boosting models
   ```

4. **Evaluate and report**:

   ```bash
   make eval   # computes metrics on CV folds and generates figures
   make report # builds the report notebook and exports PDF brief
   ```

The full pipeline should run end‑to‑end in under 20 minutes on a modern laptop using the sample dataset. CI runs only a smoke test on a tiny subset.

## Results summary

A representative results table comparing GBLUP and XGBoost across within‑environment and LOEO splits will be added after running the full pipeline. Two example figures are included below:

![Observed vs Predicted Plot](figures/observed_vs_predicted.png)

*Figure 1: Observed vs predicted phenotypes for the GBLUP model on a held‑out environment.*

![Feature Importance](figures/feature_importance.png)

*Figure 2: Feature importance from the boosting model (top PCs and environment covariates).* 

## Why this matters for MPS (Plant Breeding)

- **Real‑world data handling:** Downloading and cleaning genotype/phenotype matrices mirrors tasks in breeding programmes.
- **Genomic relationship matrices:** Understanding and implementing GRMs (VanRaden method) is foundational for genomic selection courses.
- **Model comparison:** Evaluating GBLUP versus modern machine learning highlights strengths and weaknesses of different predictive approaches.
- **Cross‑validation design:** LOEO experiments simulate predicting new sites/years, a core breeding objective.
- **Reproducibility:** The pipeline, notebooks and CI demonstrate best practices valued in graduate‑level research.

> *This project mirrors real plant‑breeding workflows—cleaning genotype/phenotype data, building a genomic relationship matrix, evaluating GBLUP vs boosting models, and validating with within‑environment and leave‑one‑environment‑out splits—exactly the skills I’ll deepen in Cornell’s MPS in Plant Breeding & Genetics.*

## License

This project is released under the MIT License. See `LICENSE` for details.