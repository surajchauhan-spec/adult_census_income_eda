# Reproducibility verification

**Base revision tested:** `df05a2063b17c348a556e9f27b9e0a2efdd15095` (original main).

Python 3.12.16 (Linux); direct analysis and notebook packages installed into a new virtual environment from the revised requirements file. `pip check` found no broken dependencies.

| Check | Result |
|---|---|
| Main EDA notebook | PASS: 25 Python code cells in order |
| Visualization notebook | PASS: 6 Python code cells in order |
| Clean environment dependency installation | PASS |
| Notebook format validation | PASS |
| Recreated cleaned dataset | PASS: 42,468 rows, 14 columns including target |
| Class counts | PASS: 32,020 at/below $50K; 10,448 above |
| Original raw Git blob | PASS: d11bc0a9804a23d2ea4b4d2ac5e32264567c46cb |
| Reproduced cleaned CSV Git blob | PASS: ccc1ce3c8d333eefdad455781e1e07145f70dac5, identical to original GitHub file |
| Figure generation | PASS: four PNG files |
| Full Jupyter kernel execution | NOT VERIFIED: sandbox blocked TCP and IPC socket binds |

The ordinary Jupyter runner is included in `scripts/run_notebooks.py`. It was attempted but the environment prevented kernel startup (before code execution). The socket-free `scripts/check_cells.py` executed every Python code cell sequentially in a fresh process per notebook, including displaying tables and generating plots. This check was repeated in a clean virtual environment and passed. Saved notebook outputs were captured by the fallback runner rather than the Jupyter wire protocol.

To run the standard notebook execution on a local computer:

```bash
python scripts/run_notebooks.py --save-outputs
```

For a socket-free code check:

```bash
python scripts/check_cells.py
```

The original raw and cleaned datasets are intentionally not changed by this update bundle.

## Windows verification
- Full Jupyter execution: PASS
- adult_income_eda.ipynb: PASS
- visualization_plots.ipynb: PASS
- Dependency check: No broken requirements found.
- Non-blocking Windows kernel warnings were observed.
