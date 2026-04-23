from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    features = [[
        data["build_time"],
        data["cpu_usage"],
        data["memory_usage"],
        data["test_failures"],
        data["dependency_error"],
        data["network_error"],
        data["disk_usage"],
        data["retry_count"],
        data["commit_size"],
        data["changed_files"],
        data["branch"],
        data["environment"]
    ]]

    prediction = model.predict(features)[0]

    return jsonify({"prediction": prediction})

app.run(host="0.0.0.0", port=5000)
