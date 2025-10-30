"""Download or fetch a breeding dataset from a public Breedbase instance.

This script downloads phenotype, genotype and environment data from a specified
`-base` (e.g. Cassavabase) and caches the files in `data/raw/`. It then
invokes data cleaning routines to produce interim files. If network access is
not available or the API is flaky, it falls back to loading a small cached
sample.

Usage:

```
python scripts/fetch_data.py --dataset cassava
```

The actual fetching logic should be implemented in `src/gs/ingest.py`.
"""

import argparse
from pathlib import Path
from gs import ingest


def main(dataset: str) -> None:
    raw_dir = Path("data/raw")
    raw_dir.mkdir(parents=True, exist_ok=True)
    interim_dir = Path("data/interim")
    interim_dir.mkdir(parents=True, exist_ok=True)
    ingest.download_dataset(dataset, raw_dir, interim_dir)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fetch breeding data from a public base")
    parser.add_argument("--dataset", type=str, default="cassava", help="Name of the dataset to fetch")
    args = parser.parse_args()
    main(args.dataset)