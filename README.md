<p align="center">
  <img src="docs/images/showcase.webp" width="100%" alt="CreditScope — Credit Risk Intelligence & Predictive Analytics">
</p>

<h1 align="center">CREDITSCOPE</h1>

<p align="center">
  <strong>Credit Risk Intelligence & Predictive Analytics</strong>
</p>

<p align="center">
  An interactive financial research platform integrating credit portfolio analysis, predictive modeling, scenario simulation, model evaluation, and explainable risk analytics.
</p>

<p align="center">
  <a href="https://danalhazmi.github.io/Credit-Risk-Analytics-Pipeline/">
    <strong>VIEW INTERACTIVE PLATFORM →</strong>
  </a>
</p>

<p align="center">
  <strong>5,000</strong> Synthetic Observations &nbsp;&nbsp;·&nbsp;&nbsp;
  <strong>1,250</strong> Holdout Records &nbsp;&nbsp;·&nbsp;&nbsp;
  <strong>3</strong> Predictive Models &nbsp;&nbsp;·&nbsp;&nbsp;
  <strong>0.778</strong> Logistic ROC-AUC
</p>

<br>

---

## 01 | THE CHALLENGE

Credit risk research requires more than a single predicted probability. Financial exposure, debt obligations, credit characteristics, model performance, and the interpretation of predictions must be examined together to understand how a model behaves.

CreditScope extends an original exploratory Python analysis into a reproducible machine learning experiment and an interactive financial research workspace.

The project addresses three questions:

1. How can credit exposure and estimated risk be explored across a portfolio of synthetic financial records?
2. How do hypothetical changes in financial inputs influence a transparent predictive model?
3. How can independent evaluation and interpretable model evidence support the assessment of predictive performance?

The project uses entirely synthetic data. It is a research prototype, not a lending or credit approval system.

<br>

---

## 02 | SYSTEM CAPABILITIES

| Area | Capability |
|---|---|
| **Credit Portfolio Intelligence** | Analyze illustrative exposure, estimated probability distributions, simulated outcomes, and risk segmentation |
| **Case Explorer** | Search, filter, sort, inspect, and export synthetic holdout observations |
| **Predictive Risk Simulation** | Modify hypothetical financial assumptions and recalculate payment, debt-to-income, loan-to-income, and estimated event probability |
| **Machine Learning Evaluation** | Compare Logistic Regression, Random Forest, and Histogram Gradient Boosting on a shared holdout dataset |
| **Explainable Risk Analytics** | Examine standardized coefficients, additive feature contributions, ROC curves, confusion matrices, and calibration |
| **Research Documentation** | Review reproducible methodology, feature definitions, limitations, and a printable research report |

<br>

---

## 03 | PLATFORM INTERFACE

The browser workspace requires no account or external services. It evaluates fictional cases using the exported logistic model entirely in the browser.

### Landing Page

The public entry point introduces the financial research platform and provides access to the interactive workspace.

<p align="center">
  <img src="docs/images/01-landing.webp" width="75%" alt="CreditScope landing page">
</p>

<br>

### Portfolio Overview

A consolidated view of synthetic credit exposure, simulated event rates, estimated probability distributions, and illustrative risk segments.

<p align="center">
  <img src="docs/images/02-portfolio.webp" width="75%" alt="Portfolio overview">
</p>

<br>

### Case Explorer

A searchable table of holdout observations with financial attributes, model estimates, risk bands, and CSV export.

<p align="center">
  <img src="docs/images/03-case-explorer.webp" width="75%" alt="Case explorer">
</p>

<br>

### Scenario Studio

Explore a fictional financial profile and recalculate an estimated adverse-event probability by adjusting seven financial inputs.

<p align="center">
  <img src="docs/images/05-scenario-studio.webp" width="75%" alt="Scenario studio">
</p>

<br>

### Risk Explainability

Inspect how each standardized model feature contributes to an individual estimate on the log-odds scale relative to the training mean.

<p align="center">
  <img src="docs/images/06-risk-factors.webp" width="75%" alt="Risk feature contributions">
</p>

<br>

### Model Evidence

Compare predictive performance across three models using the same 1,250-record holdout sample.

<p align="center">
  <img src="docs/images/07-model-comparison.webp" width="75%" alt="Model comparison">
</p>

<br>

### ROC Curve & Confusion Matrix

Examine discrimination and classification outcomes for the logistic regression baseline at the illustrative 0.50 comparison threshold.

<p align="center">
  <img src="docs/images/08-model-evaluation.webp" width="75%" alt="ROC curve and confusion matrix">
</p>

<br>

### Calibration & Interpretability

Review predicted versus observed simulated event rates alongside the standardized model coefficients.

<p align="center">
  <img src="docs/images/09-calibration.webp" width="75%" alt="Calibration and interpretability">
</p>

<br>

### Research Report

A printable research memorandum describing the dataset, methodology, evaluation, reproducibility, and responsible-use limitations.

<p align="center">
  <img src="docs/images/10-research-report.webp" width="65%" alt="Research report">
</p>

<br>

---

## 04 | RESEARCH METHODOLOGY & KEY FINDINGS

### Dataset & Feature Engineering

The new experiment consists of **5,000 synthetic financial records**, generated with random seed 42 and separated using a stratified 75/25 split: **3,750 training observations** and **1,250 independent holdout observations**.

The target represents a simulated adverse credit event over an illustrative 12-month horizon. The original 15-record exploratory dataset remains separate and is not used for model fitting.

| Model feature | Definition |
|---|---|
| **Loan-to-income** | Loan principal divided by annual income |
| **Monthly debt-to-income (DTI)** | Existing monthly obligations plus illustrative scheduled payment, divided by monthly income |
| **Credit score** | Synthetic numerical credit score |
| **Loan term** | Repayment duration in months |
| **Prior late payments** | Simulated historical late-payment count |

The scheduled payment depends on loan principal, annual rate, and term.

### Portfolio Findings

The holdout portfolio represents an illustrative combined principal of **SAR 92,735,000**. Its simulated event rate is **27.0%**, compared with the logistic model's mean estimated probability of **27.1%**.

| Illustrative risk band | Estimated probability | Holdout cases |
|---|---|---:|
| Lower | Below 10% | 322 |
| Moderate | 10% to below 25% | 423 |
| Elevated | 25% to below 40% | 215 |
| Higher | 40% and above | 290 |

The probability bands are analytical groupings rather than lending or eligibility thresholds.

### Model Performance

| Model | ROC-AUC | Accuracy | Precision | Recall | F1 | Brier score |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | **0.778** | 77.2% | 62.4% | 38.9% | 0.479 | **0.155** |
| Random Forest | 0.762 | 76.2% | 59.6% | 35.9% | 0.448 | 0.160 |
| Histogram Gradient Boosting | 0.753 | 76.6% | 59.6% | 40.7% | 0.483 | 0.165 |

Logistic Regression produced the highest ROC-AUC and lowest Brier score in this synthetic experiment. It powers scenario simulation because it supports transparent additive contributions and direct browser inference.

At the 0.50 comparison threshold, the model identified 131 of 337 simulated events, corresponding to 38.9% recall. The accuracy figure should therefore not be interpreted as reliable detection of all adverse events. The threshold is solely for comparative evaluation.

Feature contributions are standardized coefficient contributions on the log-odds scale, not causal effects or SHAP values.

<br>

---

## 05 | SYSTEM ARCHITECTURE & TECHNOLOGY

### Research Architecture

The Python pipeline generates and evaluates the predictive models. Exported observations, evaluation metrics, and fitted logistic parameters support the interactive browser workspace and optional local API.

```mermaid
flowchart TB
    A["Synthetic financial data · 5,000"] --> B["Feature engineering and simulated outcome"]
    B --> C["Stratified 75/25 split"]
    C --> D["Training set · 3,750"]
    C --> E["Holdout set · 1,250"]
    D --> F["Train three predictive models"]
    F --> G["Held-out evaluation"]
    E --> G
    F --> H["Logistic model parameters"]
    G --> I["Exported research.json"]
    H --> I
    I --> J["Static browser workspace · GitHub Pages"]
    I --> K["Optional local FastAPI"]
    J --> L["Portfolio · Cases · Scenarios · Evidence · Report"]
```

### Technology Stack

| Layer | Technologies |
|---|---|
| **Data Generation & Processing** | Python, Pandas, NumPy |
| **Predictive Modeling & Evaluation** | Scikit-learn |
| **Optional Backend** | FastAPI, Uvicorn |
| **Frontend & Visualization** | HTML, CSS, JavaScript |
| **Model Export & Integration** | JSON, browser-based logistic inference |
| **Validation** | Python unittest, FastAPI TestClient, Node.js |
| **Deployment** | GitHub Pages |

The hosted platform runs independently of the optional API. The research and browser-logic tests verify synthetic data reproducibility, the exported predictions, input validation, route rendering, filtering, and scenario sensitivity.

<br>

---

## 06 | PROJECT STRUCTURE

```text
Credit-Risk-Analytics-Pipeline/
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

The original Python analysis, CSV dataset, and exploratory charts are retained for project history. GitHub Pages serves the redesigned static application from the `gh-pages` branch.

<br>

---

## 07 | INSTALLATION & EXECUTION

### Browser Application

Open the public interactive platform from the link at the top of this README, or clone the repository and serve the static application locally.

```bash
git clone https://github.com/danalhazmi/Credit-Risk-Analytics-Pipeline.git
cd Credit-Risk-Analytics-Pipeline/creditscope
python -m http.server 8765 --directory static
```

Open `http://localhost:8765` in a browser.

### Local Research Pipeline & API

From the `creditscope/` directory, use Python 3.10 or later:

```bash
python -m venv .venv
# Activate the virtual environment for your operating system.
pip install -r requirements.txt
python train.py
python -m uvicorn server:app --host 127.0.0.1 --port 8765
```

Stop the static server before starting the local API on the same port. Interactive API documentation is available at `http://127.0.0.1:8765/docs`.

### Validation

```bash
pip install httpx
python tests/test_research.py
node tests/test_browser_logic.js
```

See [local development documentation](creditscope/README.md) for additional details.

### Project Scope

CreditScope is an independent, AI-assisted portfolio research prototype. All modeled financial records and outcomes are synthetic. No real credit bureau records, borrower applications, or lending decisions are used. No real-world fairness, calibration, regulatory compliance, or production underwriting performance has been established. Do not enter real customer or confidential financial data.

<br>

---

<p align="center">
  <strong>Designed & Developed by Dana Alhazmi</strong>
</p>

<p align="center">
  Financial Analytics · Machine Learning · Predictive Modeling · Explainable Analytics · Visual Design
</p>

<p align="center">
  <a href="https://github.com/danalhazmi">GitHub</a>
</p>
