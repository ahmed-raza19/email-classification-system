# Email Classification System

Classifies incoming emails into **Inquiry**, **Complaint**, **Feedback**, or **Spam**
using a hybrid approach: a TF-IDF + Logistic Regression model handles the general
case, with a rule-based keyword layer that catches obvious spam patterns the model
might miss.

## Architecture

```
Email (subject + body)
        │
        ▼
 Text normalization
        │
        ├──► Rule-based spam keyword check ──► Spam (if 2+ matches)
        │
        ▼
 TF-IDF vectorization
        │
        ▼
 Logistic Regression classifier ──► category + confidence
```

## Project Structure

```
02-email-classification-system/
├── data/
│   └── emails.csv          # labeled training data
├── model/                  # generated after training
├── generate_dataset.py     # builds the synthetic training dataset
├── train_model.py          # trains and saves the classifier
├── classifier.py           # hybrid classification logic
├── app.py                  # FastAPI application
├── requirements.txt
└── README.md
```

## Setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

### 1. Generate the dataset (already included, re-run to regenerate)

```bash
python generate_dataset.py
```

### 2. Train the model

```bash
python train_model.py
```

This prints a classification report and saves the trained pipeline to
`model/email_classifier.joblib`.

### 3. Run the API

```bash
uvicorn app:app --reload
```

Visit `http://127.0.0.1:8000/docs` for interactive Swagger documentation.

### 4. Classify an email

```bash
curl -X POST http://127.0.0.1:8000/classify \
  -H "Content-Type: application/json" \
  -d '{
    "subject": "Refund needed",
    "body": "I received a damaged product and support has not responded in days."
  }'
```

Response:

```json
{
  "category": "Complaint",
  "confidence": 0.41,
  "method": "ml_model"
}
```

## Swapping in Real Data

The included dataset is synthetically generated for demonstration. To use this on
real email data, replace `data/emails.csv` with your own `text,category` CSV and
re-run `train_model.py` — no other code changes required.

## Notes

- Model: TF-IDF (unigrams + bigrams) + Logistic Regression, ~96% test accuracy on
  the included synthetic dataset.
- The rule-based layer is intentionally conservative (requires 2+ matched spam
  signals) to avoid false positives on legitimate complaint emails that use urgent
  language.
