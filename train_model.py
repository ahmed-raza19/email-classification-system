"""
Trains a TF-IDF + Logistic Regression classifier on data/emails.csv
and saves the trained pipeline to model/email_classifier.joblib
"""

import os

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline


def main():
    dataframe = pd.read_csv("data/emails.csv")

    features_train, features_test, labels_train, labels_test = train_test_split(
        dataframe["text"],
        dataframe["category"],
        test_size=0.2,
        random_state=42,
        stratify=dataframe["category"],
    )

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=2)),
        ("classifier", LogisticRegression(max_iter=1000)),
    ])

    pipeline.fit(features_train, labels_train)

    predictions = pipeline.predict(features_test)
    print(classification_report(labels_test, predictions))

    os.makedirs("model", exist_ok=True)
    joblib.dump(pipeline, "model/email_classifier.joblib")
    print("Model saved to model/email_classifier.joblib")


if __name__ == "__main__":
    main()
