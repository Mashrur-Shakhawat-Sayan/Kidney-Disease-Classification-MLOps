import os
from flask import Flask, request, render_template
from src.kidneyClassifier.pipeline.stage_05_prediction import PredictionPipeline


app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return render_template("index.html", prediction="No file uploaded")

    file = request.files["file"]

    if file.filename == "":
        return render_template("index.html", prediction="No file selected")

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)

    prediction_pipeline = PredictionPipeline(filepath)
    result = prediction_pipeline.predict()

    prediction = result[0]["image"]
    confidence = result[0]["confidence"]

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence,
        image_path=filepath
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)