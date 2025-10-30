# Issue Tracker for Genomic Selection Pipeline

Use this document to create GitHub issues for each milestone in the project. Each task below corresponds to a self‑contained piece of work with a clear objective and acceptance criteria. Feel free to split or merge tasks as appropriate.

## 1. Environment and Setup

- **Conda environment and requirements** – Finalise `environment.yml` and `requirements.txt`, ensuring all packages (numpy, pandas, scikit‑learn, xgboost, lightgbm, matplotlib, pyarrow, rpy2, etc.) are specified.  
  *Acceptance criteria:* Running `conda env create -f environment.yml` creates a working environment; `pip install -r requirements.txt` succeeds.

- **Makefile targets** – Implement Makefile targets (`setup`, `data`, `train`, `eval`, `report`, `lint`, `test`, `clean`) to orchestrate the workflow.  
  *Acceptance criteria:* Running each target performs the expected action without errors.

## 2. Data Ingest and Cleaning

- **Download real dataset** – Implement `gs.ingest.download_dataset` to fetch phenotypes, genotypes and environment labels from a selected Breedbase instance (e.g. Cassavabase). Document data provenance and any licence restrictions in `data/README.md`.  
  *Acceptance criteria:* Running `make data` downloads the dataset and writes raw and interim files; fields align with phenotype, genotype and environment data.

- **Quality control & imputation** – Implement functions in `gs.clean` to filter markers by minor allele frequency and missingness and to impute missing genotype calls.  
  *Acceptance criteria:* The cleaning functions correctly reduce markers and fill missing values; interim files reflect these changes.

## 3. Feature Engineering

- **Principal components** – Implement PCA computation in `gs.features.compute_pcs` to reduce genotype dimensions. Expose number of components as a parameter.  
  *Acceptance criteria:* The function returns a DataFrame of PC scores with expected shape and variance explained.

- **Environment encoding** – Add functionality to encode categorical environment labels into numerical covariates (e.g. one‑hot or learned embeddings).  
  *Acceptance criteria:* Encoded environment covariates can be joined with genotype PCs for downstream models.

## 4. Modeling

- **Baseline models** – Implement mean predictor, OLS and Ridge regression in `gs.models`. Add options to fit on raw markers or PCs.  
  *Acceptance criteria:* Models fit without errors and return predictions matching expected dimensions.

- **GBLUP via KRR** – Implement genomic relationship matrix computation (VanRaden) in `gs.kernels` and fit kernel ridge regression in `gs.models`. Allow λ hyper‑parameter tuning via cross‑validation.  
  *Acceptance criteria:* The GBLUP model trains on the GRM and returns predictions; cross‑validation yields a sensible λ.

- **Boosting comparator** – Implement wrappers for XGBoost or LightGBM in `gs.models`, including basic hyperparameter tuning. Use PCs and environment covariates as inputs.  
  *Acceptance criteria:* The boosting model trains and predicts; feature importance can be extracted for interpretation.

## 5. Cross‑Validation

- **Within‑environment K‑fold** – Implement stratified K‑fold splitting in `gs.cv.within_env_kfold` ensuring each fold contains samples from all environments.  
  *Acceptance criteria:* Splits cover all samples without overlap; fold sizes are balanced.

- **Leave‑one‑environment‑out** – Implement LOEO splitting in `gs.cv.leave_one_env_out` to emulate predicting new site‑year combinations.  
  *Acceptance criteria:* Each unique environment is held out once, and the train/test indices cover all samples.

## 6. Metrics and Evaluation

- **Metric functions** – Implement Pearson’s r, RMSE, MAE and bootstrap confidence intervals in `gs.metrics`.  
  *Acceptance criteria:* Functions return correct values on known inputs; bootstrap CI has sensible coverage.

- **Evaluation scripts** – Implement `scripts/train.py` and `scripts/evaluate.py` to orchestrate model training, evaluation and figure generation.  
  *Acceptance criteria:* Running `make train` and `make eval` produces saved models, metrics tables and figures in the appropriate directories.

## 7. Reporting and Visualisation

- **Notebook workflows** – Flesh out `notebooks/01_eda.ipynb`, `02_baselines.ipynb`, `03_gs_models.ipynb`, and `04_report.ipynb` with code that loads data, trains models and visualises results.  
  *Acceptance criteria:* Executing the notebooks top‑to‑bottom reproduces figures and tables; results are stored in `/reports` and `/figures`.

- **Capstone brief** – Write the one‑page capstone brief in `notebooks/00_brief.ipynb` and ensure it exports to `reports/capstone_brief.pdf`.  
  *Acceptance criteria:* The PDF summarises problem, data, methods, results, limitations and next steps in one page.

## 8. Quality and CI

- **Code formatting and linting** – Configure Black and flake8; add a GitHub Actions workflow to run linting and unit tests.  
  *Acceptance criteria:* Pull requests trigger CI; linting passes and unit tests run on a small sample dataset.

- **Unit tests** – Add tests in `tests/` for cleaning functions, feature computations, kernels and metrics.  
  *Acceptance criteria:* Running `pytest` in the repository yields all tests passing.

## 9. Documentation and Polish

- **README polish** – Expand `README.md` with a concise problem statement, data description, method summaries, usage instructions, results snapshot and importance for MPS. Include at least two inline figures.  
  *Acceptance criteria:* The README is admissions‑friendly and covers all required sections.

- **Glossary and model card** – Add a glossary section explaining key terms (genotype, phenotype, environment, GBLUP, GS). Consider adding a model card in `reports/model_card.md` outlining ethics and intended use.  
  *Acceptance criteria:* Glossary entries are clear; model card covers data limitations and ethical considerations.

## 10. Stretch Goals (optional)

- **Multi‑trait models** – Extend the pipeline to predict one trait using two or more traits jointly.
- **G×E interactions** – Implement environment‑specific kernels or random intercepts to model genotype‑by‑environment interactions.
- **Hyperparameter optimisation** – Integrate Optuna for automated hyperparameter search with pruning.
- **Dockerfile** – Create a Dockerfile to encapsulate the environment for one‑shot reproducibility.