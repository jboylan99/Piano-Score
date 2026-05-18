from flask import Flask, render_template, request
import os
from basic_pitch.inference import predict_and_save

app = Flask(__name__)

uploads = "uploads"
app.config["uploads"] = uploads

outputs = "outputs"
app.config["outputs"] = outputs

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    if "audio" not in request.files:
        return "No file uploaded"

    file = request.files["audio"]

    if file.filename == "":
        return "No file selected"

    filepath = os.path.join(app.config["uploads"], file.filename)
    file.save(filepath)

    predict_and_save(
        audio_path_list=[filepath],
        model_or_model_path="basic_pitch_model",
        output_directory="outputs",
        save_midi=True,
        sonify_midi=False,
        save_model_outputs=False,
        save_notes=False
    )

    return f"File uploaded successfully: {file.filename}. MIDI file can be found in outputs."

if __name__ == "__main__":
    app.run(debug=True)