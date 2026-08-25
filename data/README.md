# Dataset setup

Large datasets are intentionally **not committed to this repository**. This keeps the repository lightweight and avoids redistributing third-party data.

## 1. Credit Card Fraud Detection

Source: [Kaggle — Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud).

Place the downloaded file here:

```text
data/raw/creditcard.csv
```

## 2. IEEE-CIS Fraud Detection

Source: [Kaggle — IEEE-CIS Fraud Detection](https://www.kaggle.com/c/ieee-fraud-detection).

Place these files in `data/raw/`:

```text
data/raw/train_transaction.csv
data/raw/train_identity.csv
data/raw/test_transaction.csv
data/raw/test_identity.csv
```

The helper scripts in `experiments/` merge and preprocess these files before model training.

## Why the data is excluded

The original academic workspace was over 20 GB. The datasets are reproducible from their public sources, while GitHub is better used for source code, experiment configuration, documentation and representative outputs.
