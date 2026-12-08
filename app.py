from flask import (
    Flask,
    render_template,
    request,
    send_from_directory
)

import os
import json

from utils.token import (
    generate_token,
    decode_token
)

from utils.steganography import (
    embed_data,
    extract_data
)

from utils.metrics import calculate_metrics


app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "outputs"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/protect")
def protect():
    return render_template("protect.html")


@app.route("/verify")
def verify():
    return render_template("verify.html")


@app.route("/create-stego", methods=["POST"])
def create_stego():

    image = request.files.get("image")

    if not image:
        return "Please upload an image."

    patient_id = request.form.get("patient_id")
    name = request.form.get("name")
    diagnosis = request.form.get("diagnosis")

    original_path = os.path.join(
        UPLOAD_FOLDER,
        image.filename
    )

    image.save(original_path)

    patient_data = {
        "patient_id": patient_id,
        "name": name,
        "diagnosis": diagnosis
    }

    token = generate_token(patient_data)

    stego_filename = "stego_" + image.filename

    stego_path = os.path.join(
        OUTPUT_FOLDER,
        stego_filename
    )

    try:

        embed_data(
            original_path,
            stego_path,
            token
        )

        mse, psnr = calculate_metrics(
            original_path,
            stego_path
        )

    except Exception as e:

        return f"Error: {str(e)}"

    return render_template(
        "result.html",
        filename=stego_filename,
        token=token,
        mse=round(mse, 6),
        psnr=round(psnr, 2)
    )


@app.route("/download/<filename>")
def download(filename):

    return send_from_directory(
        OUTPUT_FOLDER,
        filename,
        as_attachment=True
    )


@app.route("/extract", methods=["POST"])
def extract():

    image = request.files.get("stego_image")

    if not image:
        return "Please upload a stego image."

    filename = "uploaded_" + image.filename

    path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    image.save(path)

    try:

        token = extract_data(path)

        patient_data = decode_token(token)

    except Exception as e:

        return render_template(
            "tampered.html",
            message=str(e)
        )

    return render_template(
        "extracted.html",
        patient=patient_data,
        filename=filename
    )


@app.route("/uploads/<filename>")
def uploaded_file(filename):

    return send_from_directory(
        UPLOAD_FOLDER,
        filename
    )


if __name__ == "__main__":

    app.run(
        debug=True
    )