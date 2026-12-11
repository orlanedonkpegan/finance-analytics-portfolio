# Startup Funding Prediction

Academic project — Orlane Donkpêgan.

## Results

- 13,732 initial observations; 13,713 after missing targets removed.
- Five predictors, training-only preprocessing, 80/20 holdout, linear regression on log1p funding.
- Test R² 0.490, log RMSE 1.074, log MAE 0.849.
- Back-transformed MAE: USD 25.37 million (dataset unit per original notebook).
- Explanatory rather than validated prospective forecasting; financing predictors may be contemporaneous with cumulative funding.

## Reproduce

[Notebook source](analysis.ipynb) (saved execution outputs removed for public sharing). Obtain the original Kaggle file `final_data1.csv` and put it beside the notebook. Exact dataset URL and redistribution terms remain unverified, so raw data is not bundled. Install pandas, numpy, matplotlib, scikit-learn and Jupyter; run cells in order. Results reported from the original notebook; public copy not independently rerun.
