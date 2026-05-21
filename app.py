from flask import (
    Flask,
    request,
    jsonify,
    render_template,
    send_from_directory
)

import os

from werkzeug.utils import secure_filename

from config import Config

from processor import (
    generate_grayscale,
    generate_edges,
    generate_silhouette
)

from mailer import send_email


app = Flask(__name__)

app.config.from_object(Config)

app.config["MAX_CONTENT_LENGTH"] = (
    Config.MAX_CONTENT_LENGTH
)


def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in Config.ALLOWED_EXTENSIONS
    )


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/outputs/<filename>")
def output_file(filename):

    return send_from_directory(
        Config.OUTPUT_FOLDER,
        filename
    )


@app.errorhandler(413)
def too_large(e):

    return jsonify({
        "error": "File size exceeds 5MB limit"
    }), 413


@app.route("/process", methods=["POST"])
def process_image():

    if "image" not in request.files:

        return jsonify({
            "error": "No file uploaded"
        }), 400

    file = request.files["image"]

    if file.filename == "":

        return jsonify({
            "error": "Empty filename"
        }), 400

    if not allowed_file(file.filename):

        return jsonify({
            "error": "Unsupported file type"
        }), 400

    try:

        filename = secure_filename(file.filename)

        upload_path = os.path.join(
            Config.UPLOAD_FOLDER,
            filename
        )

        file.save(upload_path)

        grayscale_path = os.path.join(
            Config.OUTPUT_FOLDER,
            "grayscale.png"
        )

        border_path = os.path.join(
            Config.OUTPUT_FOLDER,
            "border.png"
        )

        silhouette_path = os.path.join(
            Config.OUTPUT_FOLDER,
            "silhouette.png"
        )

        generate_grayscale(
            upload_path,
            grayscale_path
        )

        generate_edges(
            upload_path,
            border_path
        )

        generate_silhouette(
            upload_path,
            silhouette_path
        )

        send_email([
            grayscale_path,
            border_path,
            silhouette_path
        ])

        return render_template(
            "result.html",
            grayscale="grayscale.png",
            border="border.png",
            silhouette="silhouette.png"
        )

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":

    os.makedirs(
        Config.UPLOAD_FOLDER,
        exist_ok=True
    )

    os.makedirs(
        Config.OUTPUT_FOLDER,
        exist_ok=True
    )

    app.run(debug=True)