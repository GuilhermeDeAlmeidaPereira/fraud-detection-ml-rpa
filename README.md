# Intelligent Fraud Detection — Machine Learning + Automation

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-Classification-006600)](https://xgboost.ai/)
[![Status](https://img.shields.io/badge/Portfolio-Project-2ea44f)](#)

A postgraduate capstone project that explores **financial fraud detection using Machine Learning**, combining **Random Forest**, **XGBoost**, class-imbalance handling with **SMOTE**, experiment tracking, visual evaluation and an optional **Outlook automation** step for completion alerts.

The project works with two well-known fraud datasets and was designed to compare model behaviour across different data characteristics rather than rely on a single benchmark.

## Highlights

- End-to-end Python workflow for fraud-classification experiments
- Random Forest and XGBoost model comparison
- SMOTE-based class balancing for training experiments
- Credit Card Fraud and IEEE-CIS Fraud datasets
- Confusion matrix, ROC, precision-recall, learning-curve and feature-importance plots
- Saved experiment metrics and McNemar comparison workflow
- Optional Windows/Outlook completion notification
- Large datasets, generated models and temporary outputs excluded from Git

## Representative experiment results

These are **saved results from the academic experiment configuration included in this repository**. The experiments use sampled/balanced evaluation data, so these figures should not be interpreted as production benchmarks or direct Kaggle leaderboard results.

| Dataset | Model | Accuracy | Precision | Recall |
|---|---|---:|---:|---:|
| Credit Card | Random Forest | 98.03% | 95.42% | 84.46% |
| Credit Card | XGBoost | **98.17%** | 94.81% | **86.49%** |
| IEEE-CIS | Random Forest | 82.65% | 74.92% | 69.46% |
| IEEE-CIS | XGBoost | **84.75%** | **80.47%** | **69.61%** |

### Model comparison

| Credit Card | IEEE-CIS |
|---|---|
| ![Credit Card comparison](results/plots/comparison/creditcard_metrics_comparison.png) | ![IEEE comparison](results/plots/comparison/ieee_metrics_comparison.png) |

<details>
<summary><strong>More evaluation plots</strong></summary>

### Credit Card — XGBoost

| Confusion Matrix | ROC Curve | Precision-Recall |
|---|---|---|
| ![](results/plots/creditcard_xgb/confusion_matrix.png) | ![](results/plots/creditcard_xgb/roc_curve.png) | ![](results/plots/creditcard_xgb/precision_recall_curve.png) |

### IEEE-CIS — XGBoost

| Confusion Matrix | ROC Curve | Precision-Recall |
|---|---|---|
| ![](results/plots/ieee_xgb/confusion_matrix.png) | ![](results/plots/ieee_xgb/roc_curve.png) | ![](results/plots/ieee_xgb/precision_recall_curve.png) |

</details>

## Project workflow

```mermaid
flowchart LR
    A[Raw Fraud Data] --> B[Data Loading]
    B --> C[Cleaning & Preprocessing]
    C --> D[Train/Test Sampling]
    D --> E[SMOTE on Training Data]
    E --> F1[Random Forest]
    E --> F2[XGBoost]
    F1 --> G[Evaluation]
    F2 --> G
    G --> H[Metrics & Visualisations]
    H --> I[Model Comparison]
    H --> J[Optional Outlook Alert]
```

## Repository structure

```text
.
├── data/
│   ├── README.md                 # Dataset download/setup instructions
│   ├── raw/                      # Ignored by Git
│   └── processed/                # Ignored by Git
├── experiments/
│   ├── train.py                  # Main experiment runner
│   ├── train_ieee.py             # IEEE-specific training workflow
│   ├── merge_ieee.py             # Merge IEEE transaction/identity files
│   ├── process_ieee.py           # IEEE preprocessing
│   ├── smote_sample_ieee.py      # SMOTE sampling experiment
│   ├── plot_results.py           # Evaluation visualisations
│   └── mcnemar_test.py           # RF vs XGBoost comparison
├── models/
│   ├── train_model_RandomForest.py
│   └── train_model_XGBoost.py
├── results/
│   ├── logs/                     # Saved metric JSON files
│   ├── plots/                    # Representative plots committed to Git
│   ├── predictions/              # Generated; ignored by Git
│   └── saved_models/             # Generated; ignored by Git
├── config.py
├── data_loader.py
├── preprocessing.py
├── rpa_pipeline.py
├── email_alert.py                # Optional Outlook integration
├── main.py
├── requirements.txt
├── .env.example
└── .gitignore
```
## 📄 Research Manuscript

This project was developed alongside the postgraduate research manuscript:

### *Intelligent Automation in Fraud Detection: The Role of RPA and Machine Learning*

**Authors:** Carine de Souza, Eliney Sabino, Guilherme Pereira, Josiane Rezende and Rebeca Lourenço

The manuscript provides a more detailed discussion of the research methodology, Machine Learning experiments, statistical evaluation and integration between fraud detection and Robotic Process Automation (RPA).

**Status:** Unpublished academic manuscript, revised for portfolio presentation in 2026. Not peer reviewed.

📖 **[Read the full research manuscript](docs/intelligent-automation-fraud-detection-manuscript.pdf)**

## Getting started

### 1. Clone and create an environment

```bash
git clone https://github.com/GuilhermeDeAlmeidaPereira/fraud-detection-ml-rpa.git
cd fraud-detection-ml-rpa

python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 2. Add the datasets

Follow [`data/README.md`](data/README.md). Raw and processed datasets are intentionally excluded from version control.

### 3. Prepare the data

For the IEEE-CIS workflow:

```bash
python experiments/merge_ieee.py
python experiments/process_ieee.py
```

For the Credit Card dataset, the main preprocessing flow expects `data/raw/creditcard.csv`.

### 4. Train models

```bash
# Credit Card
python experiments/train.py --base creditcard --model rf
python experiments/train.py --base creditcard --model xgb

# IEEE-CIS
python experiments/train.py --base ieee --model rf
python experiments/train.py --base ieee --model xgb
```

### 5. Compare Random Forest vs XGBoost

After generating predictions for both models:

```bash
python experiments/mcnemar_test.py --base creditcard
python experiments/mcnemar_test.py --base ieee
```

## Optional Outlook notification

The notification feature is **off by default**. On Windows with Microsoft Outlook installed, set a recipient and pass `--send-email`:

```powershell
$env:FRAUD_ALERT_EMAIL="your.email@example.com"
python experiments/train.py --base creditcard --model xgb --send-email
```

No personal email address or credential is stored in the repository.

## Technical notes and limitations

This repository preserves the core of an academic research project while presenting it as a reproducible portfolio project. A production-grade evolution would include:

- `sklearn.Pipeline` / `ColumnTransformer` to persist preprocessing with the model
- time-aware or business-realistic validation instead of only sampled evaluation
- threshold tuning and PR-AUC as primary metrics for highly imbalanced fraud data
- automated tests and CI
- model/version tracking
- an API and monitoring layer for real-time inference
- secure notification/integration services instead of local Outlook automation

These are intentionally listed because fraud detection is not just a classification problem; deployment, drift, false positives and operational controls matter as much as model accuracy.

## Academic context

This project was developed as part of postgraduate work in **Software Architecture**, exploring the integration of Machine Learning and automation for financial fraud detection.

## Author

**Guilherme de Almeida Pereira**  
Brisbane, Australia  
[LinkedIn](https://www.linkedin.com/in/guilhermedealmeidapereira/) · [GitHub](https://github.com/GuilhermeDeAlmeidaPereira)
