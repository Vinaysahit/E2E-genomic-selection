# Makefile for the genomic selection pipeline

.PHONY: setup data train eval report clean lint test

# Create and activate environment (conda recommended)
setup:
	conda env create -f environment.yml || true

# Fetch and cache the dataset
data:
	python scripts/fetch_data.py

# Train models
train:
	python scripts/train.py

# Evaluate models and generate figures
eval:
	python scripts/evaluate.py

# Build report notebook and export PDF brief
report:
	jupyter nbconvert --to html notebooks/04_report.ipynb --output reports/report.html
	# Auto-export capstone brief PDF from notebook 00_brief.ipynb
	jupyter nbconvert --to pdf notebooks/00_brief.ipynb --output reports/capstone_brief.pdf

# Run code quality checks
lint:
	flake8 src tests
	black --check src tests

# Run unit tests
test:
	pytest -q

# Remove intermediate outputs
clean:
	rm -rf data/interim/* data/processed/* reports/* figures/*