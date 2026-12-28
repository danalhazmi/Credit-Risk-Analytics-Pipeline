# CreditScope
**Credit Risk Intelligence — a transparent, reproducible research laboratory.**

CreditScope transforms the earlier exploratory Python project into an interactive credit-risk experiment. All 5,000 records in the new experiment are generated with seed 42. The original 15-record CSV and analysis remain separate and are not included in model training or the public-facing demo data.

## Run locally

From the repository root:

```bash
cd creditscope
python -m http.server 8765 --directory static
```

Open http://localhost:8765 in a browser. No credentials, external services, or API keys are required. All demo inputs and calculations stay in the browser.

For the optional Python API (Python 3.10+):

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn server:app --host 127.0.0.1 --port 8765
```

Interactive API documentation: http://localhost:8765/docs. The API exposes health, exported model parameters, and validated simulation. The browser interface works independently using the exported parameters, not by calling the API.

## Research workflow

- Portfolio overview: probability distribution, synthetic outcomes and risk segments.
- Case explorer: search, filter, inspect and export the 1,250 holdout cases.
- Scenario studio: vary seven hypothetical inputs and compute an estimated event probability using the fitted logistic model. Centered contributions add exactly on the log-odds scale.
- Model evidence: compare held-out ROC AUC and threshold-dependent metrics, inspect calibration and logistic model coefficients.
- Research report: review methodology and print or save as PDF through the browser.

## Model development and evaluation

```bash
python train.py
```

The training script creates 5,000 synthetic records and uses a stratified 75/25 split (3,750 training; 1,250 test). The synthetic outcome is an adverse credit event over an illustrative 12-month horizon. It is generated from an intentionally constructed relationship plus randomness, not real repayments. No protected demographic features enter the model.

| Model | Holdout ROC AUC | Accuracy | Recall | Brier loss |
| --- | ---: | ---: | ---: | ---: |
| Logistic regression | 0.778 | 77.2% | 38.9% | 0.155 |
| Random forest | 0.762 | 76.2% | 35.9% | 0.160 |
| Histogram gradient boosting | 0.753 | 76.6% | 40.7% | 0.165 |

All metrics are persisted in `static/research.json`; the interface shows the complete results. Accuracy and recall use the 0.50 classification threshold. Logistic regression powers the simulator because it supports exact additive explanations and direct browser inference. The bands (under 10%, 10–25%, 25–40%, 40% and above) are illustrative visual grouping only.

Monthly scheduled payment is computed from principal, annual percentage rate and term. DTI includes existing monthly obligations plus the new monthly payment divided by monthly income. Loan-to-income instead compares principal with annual income. The two ratios are deliberately distinct. Explanations are centered standardized coefficient contributions, not SHAP values. No real-world calibration, fairness, regulatory compliance, underwriting performance or credit approval is claimed.

## Validation

```bash
pip install httpx
python tests/test_research.py
node tests/test_browser_logic.js
```

The tests cover deterministic data generation, exported probabilities, API validation, consistency with all holdout predictions, six rendered route templates, filtering, and scenario sensitivity.

For an interactive browser smoke test, start the static server, install Playwright and its Chromium browser, then run:

```bash
pip install playwright
python -m playwright install chromium
python tests/browser_test.py
```

Set `CHROMIUM_PATH` to use a custom Chromium installation. The interactive browser test is supplied but has not been executed successfully in the development environment because its Chromium binary is missing.

## Design and deployment

An original financial-editorial visual identity: warm ivory, oxblood, restrained typography, Playfair Display, Manrope and DM Mono. The compact landing illustration depicts a fictional portfolio review and is generated for illustrative purposes; it does not depict actual borrowers, records, or institutions. The portfolio overview retains the histogram computed from the 1,250 synthetic holdout predictions. Fonts are bundled with their licenses. The browser application is plain HTML, CSS and JavaScript; the experimental models use Python, pandas and scikit-learn.

The static directory can be deployed to a static host when the repository owner approves publication. The optional API requires a Python host and is not deployed by GitHub Pages.

**Research prototype only.** Do not enter real customer or financial records. Not a lending decision system.
