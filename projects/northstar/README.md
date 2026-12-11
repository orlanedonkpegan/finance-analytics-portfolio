# Project Northstar | Canadian Mid-Market M&A Advisory

**Portfolio case study — Orlane Donkpegan | McGill Master of Management in Analytics**

**Status:** AI-assisted analytical draft, prepared December 2026. Review and validate the workbook and code independently before claiming the work as your own. This is an educational simulation, not a client engagement, a real transaction or investment advice.

## Business question

Could Wajax Corporation (TSX: WJX), an industrial distributor with a history of parts and engineered repair services acquisitions, acquire a fictional industrial-services company while preserving earnings and balance-sheet discipline?

## Results (CAD millions, except per-share metrics)

| Metric | Base case |
| --- | ---: |
| Standalone DCF enterprise value | 959.0 |
| Standalone equity value | 745.2 |
| Implied diluted share value | $33.51 |
| FY2025 historical close | $26.31 |
| Hypothetical target enterprise value | 60.0 |
| Total acquisition uses | 62.0 |
| First-year EPS accretion | +0.14% |
| Pro forma leverage proxy | 1.88x |
| Leverage headroom to assumed 2.0x limit | 0.12x |

**Conclusion:** Investigate the strategic fit through preliminary diligence; do not approve a bid at this stage. The base case barely exceeds EPS break-even, and a 7x purchase multiple with $3M run-rate synergies yields 0.96% dilution. Accretion is not itself proof of value creation.

## Deliverables

The workbook and pitchbook are available in the offline project package; they are not yet hosted in this repository. The Python analysis and model outputs below are hosted here.

- `Northstar_Financial_Model.xlsx` — historical inputs, editable assumptions, five-year normalized three-statement forecast, WACC and DCF, market benchmarks, acquisition sources and uses, earnings bridge, sensitivity grids, source register and balance checks.
- `Northstar_Advisory_Pitchbook.pptx` — 13-slide advisory-style presentation.
- `Transaction_Memo.md` — transaction recommendation, diligence and limitations.
- `analysis.py` and `inputs.json` — reproducible Python analysis with independent valuation, deal modelling and rule-based target screening.
- `forecast_output.csv`, `valuation_sensitivity.csv`, `deal_sensitivity.csv`, `target_screen.csv`, `results.json` — generated model outputs.

## Reproduce

Python 3.9+; no dependencies beyond the standard library. From this folder, run:

```bash
python analysis.py
```

The script reads `inputs.json` and regenerates the outputs. Change the assumptions in `inputs.json` to test alternatives; Excel is a separately editable version of the same base case. On the original inputs, Python reproduces the Excel DCF and year-one EPS accretion to floating-point precision. The Excel opening balance sheet, forecast balance sheets and sources/uses checks pass within numerical rounding.

## Methodology

1. Use FY2025 as a historical reference (2023–2025 selected metrics); do not mix later 2026 interim results into a fixed-base case.
2. Normalize for leases by treating lease principal plus cash lease interest as a rent proxy and excluding lease liabilities from funded debt. Remove right-of-use assets and lease liabilities from the opening balance sheet and adjust opening equity; aggregate remaining nonoperating items into an other-net-assets line. The forecast is an analytical, not IFRS, reconstruction.
3. Project revenue, cash-lease EBITDA, D&A, capex, operating NWC, debt interest, net income, dividends, cash and equity over five years.
4. Discount unlevered free cash flow using assumed CAPM inputs (8.50% WACC) and 2% terminal growth; deduct funded net debt. Compare to a historical close only.
5. Compare historical vendor-provided EV/EBITDA, EV/sales and P/E ratios for Wajax, Finning and Toromont. These are contextual benchmarks; vendor EBITDA and lease adjustments differ from the normalized DCF. Past acquisitions establish strategic precedent but their disclosed equity prices are not EV/EBITDA multiples.
6. Model a fictional cash-free/debt-free acquisition at 6x target EBITDA, 60% debt funding, 40% equity funding, integration costs, synergies and incremental purchase accounting amortization. The leverage ratio is a proxy, not a lender covenant ratio.
7. Screen fictional candidates using positive year-one EPS accretion, leverage no greater than 2x and assumed strategic fit of at least 4/5. The ranking is a demonstration of reproducible decision logic, not a search of real private companies.

## Limitations and next steps

- Model uses selected, not full, historical financial statements. It does not contain a full purchase price allocation, actual audited target financials, current market data, observed beta, calibrated debt costs, detailed covenant calculations, transaction EV/EBITDA precedents or a transaction-level return hurdle.
- FY2025 historical share prices and market multiples are not December 2026 quotes. Some values are rounded. The DCF is highly dependent on terminal value (73.6% of EV).
- The forecast assumes a constant funded debt balance, no new standalone acquisitions, no share repurchases, a simple cash-rent proxy and constant residual other net assets. Target financing and synergy terms are entirely hypothetical.
- Before any real transaction, obtain quality-of-earnings analysis, a target cash-flow forecast and standalone target DCF, net debt/working capital bridge, financing terms, integration plan and a full NPV/IRR analysis.
- No material from RBC, EY or the Dobson Centre is used. No relationship between these employers and the case is implied.

## Sources

- **S1:** [FY2025 consolidated annual report, financial statements and notes](https://financialfilings.com/filings/wajax-corporation/annual-report/2026/47510927/)
- **S1a:** [FY2025 company results (non-GAAP reconciliation; March 2, 2026)](https://www.newswire.ca/news-releases/wajax-announces-2025-fourth-quarter-and-annual-results-883192383.html)
- **S2:** [FY2024 company results with FY2023 comparatives (March 4, 2025)](https://www.newswire.ca/news-releases/wajax-announces-2024-fourth-quarter-and-annual-results-880112621.html)
- **S3:** [Wajax FY2025 market ratios and close](https://stockanalysis.com/quote/tsx/WJX/financials/ratios/)
- **S4:** [Finning FY2025 market ratios](https://stockanalysis.com/quote/tsx/FTT/financials/ratios/)
- **S5:** [Toromont FY2025 market ratios](https://stockanalysis.com/quote/tsx/TIH/financials/ratios/)
- **S6:** [Tundra acquisition final price in 2021 results](https://investors.wajax.com/2022-03-07-WAJAX-ANNOUNCES-2021-FOURTH-QUARTER-AND-ANNUAL-RESULTS)
- **S7:** [Delom announced acquisition consideration](https://investors.wajax.com/2018-10-16-Wajax-Announces-Acquisition-of-Groupe-Delom-Inc)