# Adult Census Income — Exploratory Data Analysis

An exploratory data analysis (EDA) project investigating which recorded characteristics are associated with annual income above $50,000 in historical U.S. census data. It demonstrates reproducible data cleaning, visualization, statistical association and responsible interpretation using Python.

## Project at a glance

| Measure | Value |
|---|---:|
| Raw records | 48,842 |
| Cleaned records | 42,468 |
| Cleaned input features | 13 |
| Records earning >$50K | 10,448 (24.6%) |
| Records earning ≤$50K | 32,020 (75.4%) |

This project is **descriptive**, not a trained prediction model. Rates and statistical associations are calculated on the unweighted cleaned records.

## Key findings

- Relationship and marital status have the largest observed categorical associations with income (Cramér's V ≈ 0.453 and 0.445).
- Education and occupation also show substantial marginal associations (V ≈ 0.362 and 0.338).
- Education number has the strongest numerical association among the features tested (Pearson r ≈ 0.330).
- The Wife group has a slightly higher observed rate above $50K (46.92%, n=2,242) than Husband (46.04%, n=16,641). Husband has more higher-income records in absolute terms.
- The higher-income class is a minority of the cleaned dataset. Retained outliers in capital gain/loss are assessed as plausible, not automatically removed.

These are sample associations, not causal effects or evidence of independent feature importance.

![Income class distribution](reports/figures/income_distribution.png)

![Within-group income rates by relationship](reports/figures/relationship_income_rates.png)

## Technical workflow

1. Standardize column names and categorical values; convert `?` to missing values and retain unknowns explicitly.
2. Encode the income target, remove the sampling-weight field for the original unweighted analysis and apply the original de-duplication policy.
3. Inspect distributions, outliers and class imbalance.
4. Assess numerical relationships using Pearson correlation with a binary target and categorical relationships using chi-square and Cramér's V, including expected-count diagnostics.
5. Compare within-group income rates with denominators; explore education, occupation and working-hours combinations.
6. Summarize limitations, potential bias and reproducible execution.

## Repository structure

```text
adult_census_income_eda/
├── data/
│   ├── raw_data.csv
│   └── cleaned_data.csv
├── notebooks/
│   ├── adult_income_eda.ipynb
│   └── visualization_plots.ipynb
├── reports/
│   ├── eda_summary.md
│   └── figures/
├── scripts/
│   ├── run_notebooks.py
│   └── check_cells.py
├── requirements.txt
└── README.md
```

## Get started

The direct dependencies are pinned to versions used for the Python 3.12 execution check. Create a virtual environment in the repository root.

**Windows (PowerShell)**

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe scripts/run_notebooks.py --save-outputs
```

**macOS/Linux**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/run_notebooks.py --save-outputs
```

In VS Code, select the project virtual environment as the Python notebook kernel, then run [the EDA notebook](notebooks/adult_income_eda.ipynb) followed by [the visualization notebook](notebooks/visualization_plots.ipynb). The first regenerates `data/cleaned_data.csv`; the second generates figures in `reports/figures/`. The source CSV remains unchanged.

If local Jupyter sockets are unavailable, use `python scripts/check_cells.py --save-outputs` in the environment to execute every Python cell in dependency order (fresh process per notebook). This fallback is not a Jupyter kernel protocol test.

**Stack:** Python, Pandas, NumPy, SciPy, Matplotlib, Seaborn, Jupyter-compatible notebooks, Git.

## Dataset source and scope

The repository data matches the 48,842-record format and variables of the [UCI Adult / Census Income dataset](https://archive.ics.uci.edu/dataset/2/adult), an extract from the 1994 U.S. Census database. The original download location or transformation history of this repository's CSV was not recorded, so its exact provenance is not independently verified. See the UCI dataset page for its metadata and reuse terms.

## Responsible interpretation

- This historical, selected sample and fixed income threshold cannot establish current income patterns, inflation-adjusted wages, or population prevalence.
- The analysis omits `fnlwgt`, a census sampling weight. Removing it before de-duplication collapses some matching profiles (which may represent distinct individuals). Results apply only to the cleaned unweighted sample.
- Demographic fields such as recorded sex and race, and proxy attributes, can reflect historical inequities. Group differences must not be used to judge individuals or automate employment, credit or eligibility decisions.
- Chi-square p-values are exploratory, depend on assumptions and are not a measure of effect size. Sparse expected cells can make the approximation unreliable. No adjustment for multiple comparisons or confounders was made.
- A future classifier would need an untouched test set, suitable performance metrics, subgroup assessment, and documented fairness and intended-use requirements.

Read the [detailed EDA report](reports/eda_summary.md) for the numerical results and caveats.

## Author

Suraj Chauhan — Data Science and Machine Learning portfolio.
