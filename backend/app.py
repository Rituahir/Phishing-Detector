from flask import Flask, request, jsonify
import joblib
from feature_extraction import extract_features

app = Flask(__name__)

model = joblib.load("../model/phishing_model.pkl")

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json
    url = data["url"]

    features = extract_features(url)

    prediction = model.predict([features])[0]

    if prediction == 1:
        result = "Phishing Website"
    else:
        result = "Legitimate Website"

    return jsonify({"prediction": result})


if __name__ == "__main__":
    app.run(debug=True)