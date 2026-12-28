<p align="center">
  <img src="docs/images/showcase.webp" alt="CreditScope — Credit Risk Intelligence and Predictive Analytics project showcase" width="100%">
</p>

# CreditScope
### Credit Risk Intelligence & Predictive Analytics

An interactive financial research platform that connects synthetic credit portfolio analysis, predictive modeling, scenario simulation, and explainable risk estimates in one reproducible workflow.

**[Explore CreditScope ↗](https://danalhazmi.github.io/Credit-Risk-Analytics-Pipeline/)** — interactive browser demo, no account required.

> This is an independent research prototype using entirely synthetic data. It is not a lending, underwriting, credit approval, or eligibility decision system.

## Research overview

| Generated observations | Training records | Holdout records | Models compared | Logistic ROC-AUC |
| :---: | :---: | :---: | :---: | :---: |
| 5,000 | 3,750 | 1,250 | 3 | 0.778 |

CreditScope extends the original exploratory Python analysis into a complete research workflow. It combines reproducible model development with a browser-based analytical workspace and an optional local API. The original 15-record dataset and its exploratory analysis are preserved separately and excluded from the new experiment.

## Platform capabilities

| Workspace | What it demonstrates |
| --- | --- |
| **Portfolio overview** | Credit exposure, estimated probability distributions, and illustrative risk segmentation. |
| **Case explorer** | Search, filter, sort, inspect, and export synthetic holdout records as CSV. |
| **Scenario studio** | Modify hypothetical financial inputs, recalculate an estimate, and inspect the contribution of each model feature. |
| **Model evidence** | Compare three predictive models using independent holdout results, ROC curves, calibration, and confusion matrices. |
| **Research report** | Review data methodology, reproducibility, feature definitions, and model limitations; print or save as PDF. |

## Application walkthrough

### Landing page

<img src="docs/images/01-landing.webp" alt="CreditScope landing page" width="100%">

### Portfolio overview

Explore 1,250 synthetic holdout cases with an illustrative combined principal of **SAR 92,735,000**. The simulated event rate is 27.0%, compared with a mean logistic model estimate of 27.1%.

<img src="docs/images/02-portfolio.webp" alt="Portfolio overview with risk distribution and segmentation" width="100%">

### Case explorer

Inspect individual records, financial attributes, model estimates, risk bands, and simulated outcomes.

<img src="docs/images/03-case-explorer.webp" alt="Searchable case explorer with synthetic holdout records and CSV export" width="100%">

### Scenario studio

Experiment with seven financial inputs: annual income, principal, existing monthly obligations, annual rate, loan term, synthetic credit score, and prior late payments. The interface calculates an illustrative payment, debt-to-income ratio, loan-to-income ratio, and estimated adverse-event probability.

<img src="docs/images/05-scenario-studio.webp" alt="Scenario studio with financial assumptions and a simulated 73.7 percent probability" width="100%">

<details>
<summary>Risk explainability and full scenario detail</summary>

<img src="docs/images/06-risk-factors.webp" alt="Additive feature contributions relative to the training mean" width="100%">

<img src="docs/images/04-scenario-detail.webp" alt="Scenario detail showing the financial inputs, estimated probability and contributions" width="100%">

</details>

### Model evidence

Compare held-out performance and inspect the evidence behind the logistic regression baseline.

<img src="docs/images/07-model-comparison.webp" alt="Model comparison table with performance metrics" width="100%">

<details>
<summary>ROC curve, confusion matrix, calibration, and interpretability</summary>

<img src="docs/images/08-model-evaluation.webp" alt="Logistic ROC curve and confusion matrix" width="100%">

<img src="docs/images/09-calibration.webp" alt="Calibration plot and standardized logistic coefficients" width="100%">

</details>

### Research report

A concise model card documenting the experiment, its assumptions, evaluation, responsible-use boundaries, and reproducibility. The report can be printed or saved as PDF directly from the workspace.

<details>
<summary>View the complete research report</summary>

<img src="docs/images/10-research-report.webp" alt="Full CreditScope research report" width="100%">

</details>

## Architecture

The research pipeline generates and evaluates the models in Python. Exported observations, metrics, and logistic regression parameters power the static browser workspace. No API service or credentials are required for the public demo.

```mermaid
flowchart TD
    A["Synthetic financial data<br/>5,000 observations"] --> B["Feature engineering<br/>and simulated outcome"]
    B --> C["Stratified 75/25 split"]
    C --> D["Training set · 3,750"]
    C --> E["Holdout set · 1,250"]
    D --> F["Train three predictive models"]
    F --> G["Held-out evaluation"]
    E --> G
    F --> H["Logistic model parameters"]
    G --> I["Exported research.json"]
    H --> I
    I --> J["Static browser workspace<br/>GitHub Pages"]
    I --> K["Optional local FastAPI"]
    J --> L["Portfolio · Cases · Scenarios<br/>Model evidence · Report"]
```

## Data and methodology

- **Data generation:** 5,000 fictional financial records, reproducible with random seed 42.
- **Target:** a simulated adverse credit event over an illustrative 12-month horizon, sampled from a documented synthetic process.
- **Feature engineering:** loan-to-income, total monthly DTI, credit score, loan term, and prior late payments.
- **Evaluation:** a stratified 75/25 train/holdout split; holdout observations are not used for fitting.
- **Modeling:** Logistic Regression, Random Forest, and Histogram Gradient Boosting.
- **Inference:** exported logistic coefficients, means, scales, and intercept enable local browser scoring.
- **Interpretability:** additive standardized feature contributions on the log-odds scale, relative to the training mean; these are not causal effects or SHAP values.

The two financial ratios are intentionally distinct:

| Feature | Definition |
| --- | --- |
| Loan-to-income | Loan principal / annual income |
| Monthly DTI | (Existing monthly obligations + illustrative scheduled monthly payment) / monthly income |

The scheduled payment depends on principal, annual rate, and term. The annual rate influences DTI through that payment.

## Model performance

Measured on the same 1,250-record synthetic holdout sample.

| Model | ROC-AUC | Accuracy | Precision | Recall | F1 | Brier score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Logistic Regression | **0.778** | 77.2% | 62.4% | 38.9% | 0.479 | **0.155** |
| Random Forest | 0.762 | 76.2% | 59.6% | 35.9% | 0.448 | 0.160 |
| Histogram Gradient Boosting | 0.753 | 76.6% | 59.6% | 40.7% | 0.483 | 0.165 |

Logistic regression powers the simulator because it supports transparent additive explanations. It also achieved the highest ROC-AUC and lowest Brier score in this experiment. Its recall at the comparison threshold is only 38.9%, so the reported accuracy must not be interpreted as reliable detection of all simulated events.

The 0.50 classification threshold is used only for comparative evaluation. The risk bands are visual groupings, not eligibility rules.

| Illustrative band | Estimated probability | Holdout cases |
| --- | --- | ---: |
| Lower | Below 10% | 322 |
| Moderate | 10% to below 25% | 423 |
| Elevated | 25% to below 40% | 215 |
| Higher | 40% and above | 290 |

## Tools and technologies

| Layer | Technologies |
| --- | --- |
| Data generation & processing | Python, Pandas, NumPy |
| Machine learning & evaluation | Scikit-learn |
| Optional local API | FastAPI, Uvicorn |
| User interface | HTML, CSS, JavaScript |
| Static deployment | GitHub Pages |

## Repository structure

```text
.
├── README.md
├── docs/
│   └── images/                 # Showcase and application screenshots
├── creditscope/
│   ├── train.py                # Synthetic data, training, and evaluation
│   ├── server.py               # Optional local FastAPI
│   ├── requirements.txt
│   ├── static/
│   │   ├── index.html
│   │   ├── styles.css
│   │   ├── app.js
│   │   ├── research.json       # Exported model, metrics, and holdout data
│   │   ├── fonts/
│   │   └── media/
│   └── tests/                  # Research and browser-logic validation
├── analysis.py                 # Original exploratory pipeline
├── credit_data.csv             # Original 15-record dataset
├── credit_score_vs_status.png
└── debt_to_income_vs_status.png
```

## Run locally

Clone the repository and start the static application:

```bash
git clone https://github.com/danalhazmi/Credit-Risk-Analytics-Pipeline.git
cd Credit-Risk-Analytics-Pipeline/creditscope
python -m http.server 8765 --directory static
```

Open [localhost:8765](http://localhost:8765). All demo inputs are processed in the browser; no credentials or external API calls are required.

<details>
<summary>Regenerate the experiment and run the optional API</summary>

From the `creditscope/` directory, use Python 3.10+:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python train.py
python -m uvicorn server:app --host 127.0.0.1 --port 8765
```

Local API documentation: [localhost:8765/docs](http://localhost:8765/docs). Stop the static server before starting the API on the same port. GitHub Pages hosts only the static application.

Validation commands:

```bash
pip install httpx
python tests/test_research.py
node tests/test_browser_logic.js
```

See [development documentation](creditscope/README.md) for more details.

</details>

## Limitations and responsible use

All results describe the synthetic data-generation experiment only. No actual credit bureau records, borrower applications, or real-world lending outcomes are used in model training. No real-world calibration, fairness, regulatory compliance, or production underwriting performance has been established. Do not enter real customer or confidential financial data.

---

[GitHub](https://github.com/danalhazmi)
