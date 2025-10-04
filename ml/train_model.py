# ml/train_model.py
import pandas as pd
import joblib
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix

DATA_PATH = "expenses.csv"
MODEL_PATH = "model.joblib"

def load_data(path=DATA_PATH):
    df = pd.read_csv(path)
    # basic cleaning: drop na
    df = df.dropna(subset=["description", "category"])
    X = df["description"].astype(str)
    y = df["category"].astype(str)
    return X, y

def train_and_save():
    X, y = load_data()
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    pipeline = make_pipeline(
        TfidfVectorizer(ngram_range=(1,2), max_features=20000),
        MultinomialNB()
    )
    print("Training model...")
    pipeline.fit(X_train, y_train)
    preds = pipeline.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, preds))
    print("Classification report:\n", classification_report(y_test, preds))
    joblib.dump(pipeline, MODEL_PATH)
    print(f"Saved model to {MODEL_PATH}")

if __name__ == "__main__":
    train_and_save()
