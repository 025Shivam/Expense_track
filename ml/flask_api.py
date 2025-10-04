# ml/flask_api.py
from flask import Flask, request, jsonify
import joblib
import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.joblib")
app = Flask(__name__)

print("Loading model from", MODEL_PATH)
model = joblib.load(MODEL_PATH)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json
    if not data or "description" not in data:
        return jsonify({"error": "send JSON with 'description'"}), 400
    desc = data["description"]
    preds = model.predict([desc])
    # If model supports predict_proba:
    scores = {}
    if hasattr(model, "predict_proba"):
        proba = model.predict_proba([desc])[0]
        for cls, p in zip(model.classes_, proba):
            scores[cls] = float(p)
    return jsonify({"category": str(preds[0]), "scores": scores})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
