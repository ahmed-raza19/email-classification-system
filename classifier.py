"""
Hybrid email classifier: a trained ML model handles the general case,
with a lightweight rule-based layer that catches obvious spam patterns
the model might miss on short or adversarial inputs.
"""

import re

import joblib

MODEL_PATH = "model/email_classifier.joblib"

SPAM_KEYWORDS = [
    "click here", "click this link", "verify your password", "verify your details",
    "free gift card", "you have won", "you've won", "claim your prize",
    "act now", "limited time offer", "no credit card needed", "work from home",
    "bank details", "inheritance", "lowest prices guaranteed", "100% free",
    "winner", "congratulations you",
]


class EmailClassifier:
    def __init__(self, model_path: str = MODEL_PATH):
        self.pipeline = joblib.load(model_path)
        self.categories = list(self.pipeline.named_steps["classifier"].classes_)

    @staticmethod
    def _clean(text: str) -> str:
        text = text.strip().lower()
        text = re.sub(r"\s+", " ", text)
        return text

    def _rule_based_spam_score(self, text: str) -> int:
        cleaned = self._clean(text)
        return sum(1 for keyword in SPAM_KEYWORDS if keyword in cleaned)

    def classify(self, subject: str, body: str) -> dict:
        full_text = f"{subject or ''} {body or ''}".strip()
        if not full_text:
            return {"category": "Unknown", "confidence": 0.0, "method": "none"}

        spam_hits = self._rule_based_spam_score(full_text)

        probabilities = self.pipeline.predict_proba([full_text])[0]
        best_index = probabilities.argmax()
        ml_category = self.categories[best_index]
        ml_confidence = float(probabilities[best_index])

        if spam_hits >= 2:
            return {
                "category": "Spam",
                "confidence": round(min(0.99, 0.6 + spam_hits * 0.1), 2),
                "method": "rule_based_override",
            }

        return {
            "category": ml_category,
            "confidence": round(ml_confidence, 2),
            "method": "ml_model",
        }


if __name__ == "__main__":
    classifier = EmailClassifier()
    samples = [
        ("Question about pricing", "Hi, what is the price for the smart watch?"),
        ("Terrible experience", "My order arrived broken and support is ignoring me."),
        ("CONGRATULATIONS!!!", "You have won a free prize, click here now to claim it!"),
        ("Thanks", "The team was super helpful, really appreciate it."),
    ]
    for subject, body in samples:
        print(subject, "->", classifier.classify(subject, body))
