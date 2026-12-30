from pathlib import Path
from uuid import uuid4

from flask import Flask, jsonify, request, send_from_directory
from werkzeug.utils import secure_filename


# Application
app = Flask(__name__)

# Configuration
UPLOAD_DIR = Path(app.root_path) / "uploads"

app.config["MAX_CONTENT_LENGTH"] = 15 * 1024 * 1024  # 15 MB

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


# HTTP GET: serve static HTML
@app.get("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


# HTTP GET: health check
@app.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "application": "PlantOps AI"
    })


# HTTP POST: upload PDF
@app.post("/api/upload")
def upload_pdf():

    # Get uploaded file
    uploaded_file = request.files.get("file")

    if uploaded_file is None or not uploaded_file.filename:
        return jsonify({
            "error": "No file provided"
        }), 400

    # Validate extension
    original_name = secure_filename(uploaded_file.filename)

    if not original_name.lower().endswith(".pdf"):
        return jsonify({
            "error": "Only PDF files are allowed"
        }), 400

    # Validate PDF signature
    header = uploaded_file.stream.read(5)
    uploaded_file.stream.seek(0)

    if header != b"%PDF-":
        return jsonify({
            "error": "Invalid PDF file"
        }), 400

    # Generate unique filename
    filename = f"{uuid4().hex}_{original_name}"

    # Save file
    file_path = UPLOAD_DIR / filename
    uploaded_file.save(file_path)

    return jsonify({
        "status": "success",
        "message": "PDF uploaded successfully",
        "filename": filename,
        "size": file_path.stat().st_size
    }), 201


# Handle oversized files
@app.errorhandler(413)
def file_too_large(error):
    return jsonify({
        "error": "File exceeds the 15 MB limit"
    }), 413


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )