# Data sources

| Dataset | Source | Author | Data period | Downloaded | Licence | Local path |
|---|---|---|---|---|---|---|
| Rent Pricing Kuala Lumpur Malaysia (mudah.my listings, 19,991 rows) | Kaggle (ariewijaya) | A.A. Wijaya | ~early 2023 | 2026-11-21 | Attribution 4.0 International (CC BY 4.0) | data/raw/mudah_kl_selangor.csv |

Raw data is not stored in git. It will be versioned with DVC.
## How to get the data
1. Download the dataset from Kaggle (see table above) and unzip it.
2. Save it as `data/raw/mudah_kl_selangor.csv`.
3. Run `uv run dvc status` to confirm it matches the tracked version (md5 `577b59750c04af4826f834f3f06d73e5`).
