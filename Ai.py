# train_model.py

import numpy as np
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

# Example dataset (Replace with real labeled password dataset if available)
passwords = [
    "123456", "password", "qwerty", "admin123",
    "StrongPass!23", "P@ssw0rd2024!", "Very$ecure#789",
    "letmein", "iloveyou", "Welcome1"
]

labels = [0,0,0,0,1,1,1,0,0,1]  # 0 = Weak, 1 = Strong

model = Pipeline([
    ('tfidf', TfidfVectorizer(analyzer='char', ngram_range=(2,4))),
    ('clf', LogisticRegression())
])

model.fit(passwords, labels)

joblib.dump(model, "password_model.pkl")

print("Model trained and saved.")