# Adult Income EDA — Summary and Limitations

## 1. Data preparation

The input has 48,842 rows and 15 columns. Column labels and text were standardized; missing categorical values were labeled unknown; income was mapped to 0 (≤$50K) or 1 (>$50K). The original workflow omits the census sampling weight (`fnlwgt`) and removes matching rows after this omission. This retains 42,468 records and 13 input features, removing 6,374 rows under that policy.

Only 29 records are exact duplicates in the original input before normalization and feature removal. Thus the larger number removed should not be interpreted as proven duplicate respondents: identical remaining attributes may describe distinct people. Population-level inference would require retaining sample weights and respecting survey design. The raw data is not modified.

## 2. Class balance and distributions

| Annual income class | Records | Share |
|---|---:|---:|
| ≤$50K | 32,020 | 75.40% |
| >$50K | 10,448 | 24.60% |

Working hours concentrate around 40 per week and age has a right tail. Capital gains and losses are zero-heavy with extreme values. Plausible unusual values are retained rather than deleted automatically.

## 3. Numerical associations

Pearson r with a binary outcome is the point-biserial correlation. Values are marginal, unadjusted associations.

| Feature | Pearson r |
|---|---:|
| education_num | 0.330 |
| capital_gain | 0.233 |
| hours_per_week | 0.222 |
| age | 0.207 |
| capital_loss | 0.151 |

The correlations are positive and modest. The large sample produces small p-values even for modest relationships; a p-value rounded to zero is not literally zero. Neither correlation nor statistical significance establishes causation.

## 4. Categorical associations

| Feature | Cramér's V |
|---|---:|
| relationship | 0.453 |
| marital_status | 0.445 |
| education | 0.362 |
| occupation | 0.338 |
| sex | 0.212 |
| workclass | 0.179 |
| race | 0.109 |
| native_country | 0.103 |

Cramér's V measures nominal association with income in the cleaned sample. Native country has sparse expected cells (minimum below one), so its chi-square approximation warrants caution. Workclass and occupation also have some expected cells below five; review the notebook diagnostics. Results are unadjusted for multiple tests and survey design. Pearson r and Cramér's V have different interpretations; their numerical magnitudes should not be treated as directly comparable.

## 5. Relationship and subgroup rates

| Relationship | Total records | Above $50K | Rate above $50K |
|---|---:|---:|---:|
| Wife | 2,242 | 1,052 | 46.92% |
| Husband | 16,641 | 7,662 | 46.04% |
| Not in family | 11,384 | 1,263 | 11.09% |
| Unmarried | 4,876 | 308 | 6.32% |
| Other relative | 1,475 | 52 | 3.53% |
| Own child | 5,850 | 111 | 1.90% |

The Wife category has the highest observed proportion, while Husband has the highest absolute count of higher-income records. These distinctions matter when group sizes differ. Age, education, occupation and other factors may confound comparisons, so rates alone cannot establish causal effects.

Cross-tabulations of occupation by hours worked, and education by occupation, report group sizes and income rates. The notebook excludes groups with fewer than 30 records only from ranked summaries; this is a descriptive reporting threshold, not a guarantee of precision. People who do not fit a group pattern are ordinary variation, not verified data anomalies.

## 6. Limitations and fairness

- The reference dataset is an extract of historical U.S. census data ([UCI Adult](https://archive.ics.uci.edu/dataset/2/adult)); exact initial download provenance is not recorded in this repository. Do not generalize to today's wages or other countries.
- The fixed income threshold is historical. Results describe the cleaned sample rather than the U.S. population.
- Recorded demographic characteristics and proxy variables can reflect inequities. Observed differences do not justify unequal treatment.
- Survey weights, selection, de-duplication, missingness, confounding and sparse groups limit inference.
- No model was trained; predictive accuracy, fairness metrics and causal effects are not assessed. Do not deploy the analysis for hiring, lending or eligibility decisions. Future ML work should use data splits, subgroup evaluation, documented intended use and leakage checks.

## Conclusion

Relationship, marital status, education and occupation have the largest observed categorical associations among the variables examined. Numerical associations are modest. The analysis supports descriptive hypotheses for further work, not causal or individual predictions.
