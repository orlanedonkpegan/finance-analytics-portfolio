# AI-Powered Financial Distress Screening

Individual MGSC 673 project, Fall 2026 — Orlane Donkpêgan.

## Results

- 5,910 observations; 887 in held-out testing.
- Selected neural network: average precision 0.4846 versus logistic regression 0.3984.
- At top-decile screening capacity, 37 of 62 bankruptcies captured (59.68%), versus 36 (58.06%) for logistic regression.
- The added operational benefit is modest; historical data and an internal split do not establish external validity.

## Reproduce

[Notebook source](analysis.ipynb) (saved execution outputs removed for public sharing). Obtain the fifth-year ARFF file from the [UCI Polish Companies Bankruptcy dataset](https://archive.ics.uci.edu/dataset/365/polish+companies+bankruptcy+data), name it `5year.arff`, and place it beside the notebook. Install pandas, numpy, scipy, scikit-learn, matplotlib, torch and Jupyter; run cells in order. Dataset is not bundled. Results reported from the original notebook; public copy not independently rerun.
