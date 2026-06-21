<div align="center">

# 📧 Email Classification System

### Hybrid ML + rule-based email triage — classifies emails into Inquiry, Complaint, Feedback, or Spam in real time.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.5-F7931E?logo=scikitlearn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Status](https://img.shields.io/badge/Status-Active-success)

[Overview](#-overview) • [Features](#-features) • [How It Works](#-how-it-works) • [Getting Started](#-getting-started) • [API Reference](#-api-reference) • [Performance](#-model-performance)

</div>

---

## 📌 Overview

This system automatically sorts incoming emails into one of four categories —
**Inquiry**, **Complaint**, **Feedback**, or **Spam** — using a TF-IDF +
Logistic Regression model, backed by a lightweight rule-based layer that
catches obvious spam patterns the model might miss on short or adversarial
inputs.

Built as part of the **Calder AI/ML Internship** project assignment.

## ✨ Features

- 🧠 **Hybrid classification** — ML model for nuance, rule-based overrides for obvious spam
- ⚡ **Fast inference** via TF-IDF + Logistic Regression (no heavy dependencies)
- 🌐 **REST API** built with FastAPI, fully documented via Swagger UI
- 📊 **96% test accuracy** on the included dataset
- 🔄 **Swap-in your own data** — works on any `text,category` CSV
- ✅ **Confidence scores** returned with every prediction

## 🧠 How It Works

```mermaid
flowchart TD
    A["📨 Incoming Email<br/>(subject + body)"] --> B[Text Normalization]
    B --> C{Rule-Based<br/>Spam Keyword Check}
    C -->|"2+ spam signals"| D["🚫 Spam<br/>(rule_based_override)"]
    C -->|Clean| E[TF-IDF Vectorization]
    E --> F[Logistic Regression Classifier]
    F --> G["📂 Inquiry / Complaint /<br/>Feedback / Spam + confidence"]
```

## 🛠️ Tech Stack

| Component         | Technology                                  |
| ----------------- | ------------------------------------------- |
| API Framework     | FastAPI + Uvicorn                           |
| ML Model          | scikit-learn (TF-IDF + Logistic Regression) |
| Data Handling     | pandas                                      |
| Model Persistence | joblib                                      |

## 📁 Project Structure

```
email-classification-system/
├── data/
│   └── emails.csv          # labeled training data
├── model/                  # generated after training (gitignored)
├── generate_dataset.py     # builds the synthetic training dataset
├── train_model.py          # trains and saves the classifier
├── classifier.py           # hybrid classification logic
├── app.py                  # FastAPI application
├── requirements.txt
└── README.md
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10+

### Installation

```bash
git clone https://github.com/<your-username>/email-classification-system.git
cd email-classification-system

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### Train the model

```bash
python generate_dataset.py   # (optional) regenerate training data
python train_model.py        # trains and saves model/email_classifier.joblib
```

### Run the API

```bash
uvicorn app:app --reload
```

Open **http://127.0.0.1:8000/docs** for interactive Swagger documentation.

## 📡 API Reference

| Method   | Endpoint      | Description                         |
| -------- | ------------- | ----------------------------------- |
| `GET`  | `/`         | Health check + available categories |
| `POST` | `/classify` | Classify an email by subject + body |

### Example Request

```bash
curl -X POST http://127.0.0.1:8000/classify \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "Refund needed",
    "body": "I received a damaged product and support has not responded in days."
  }'
```

### Example Response

```json
{
  "category": "Complaint",
  "confidence": 0.41,
  "method": "ml_model"
}
```

## 📊 Model Performance

Evaluated on a held-out 20% test split:

| Category                   | Precision | Recall | F1-Score       |
| -------------------------- | --------- | ------ | -------------- |
| Complaint                  | 1.00      | 0.83   | 0.91           |
| Feedback                   | 0.92      | 1.00   | 0.96           |
| Inquiry                    | 1.00      | 1.00   | 1.00           |
| Spam                       | 0.92      | 1.00   | 0.96           |
| **Overall Accuracy** |           |        | **0.96** |

## 🔄 Extending This Project

Replace `data/emails.csv` with your own `text,category` CSV and re-run
`train_model.py` — no other code changes required. To add categories, just
include them in your CSV; the model adapts automatically.

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built by [Your Name]** · [GitHub](https://github.com/<your-username>) · [LinkedIn](https://linkedin.com/in/<your-profile>)

</div>
