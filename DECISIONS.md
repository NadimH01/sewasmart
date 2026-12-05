# Decision log

| # | Decision | Reason | Alternative rejected |
|---|---|---|---|
| 1 | uv + lockfile for environments | Fast, reproducible installs | conda (slow), pip without lock |
| 2 | Python 3.12 | Widest support across ML/geospatial libraries | 3.14 (newer, some libraries may lag) |
| 3 | src/ package layout | Importable, testable code; notebooks only explore | Logic inside notebooks |
| 4 | Pre-commit: gitleaks, detect-private-key, nbstripout, ruff | Block secrets and data leaks automatically | Relying on manual checks |
| 5 | DVC with a local remote for raw data | Version data outside git; dataset licence may not allow public re-upload | Committing CSVs to git; public cloud remote |
| 6 | HTTPS + GitHub CLI for pushing | Local network blocks the SSH protocol | SSH on port 22 or 443 |
