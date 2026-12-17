from __future__ import annotations


import shutil
import subprocess
import sys
import time
from pathlib import Path

from flask import Flask, jsonify, render_template, request, send_file, url_for
from werkzeug.utils import secure_filename

BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input"
FRAMES_DIR = BASE_DIR / "frames"
PROCESSED_DIR = BASE_DIR / "processed_frames"
OUTPUT_FILE = BASE_DIR / "final_output.mp4"

ALLOWED_VIDEO_EXTENSIONS = {"mp4", "avi", "mov", "mkv"}
PIPELINE_SCRIPTS = ["extraction.py", "remove_bg.py", "reattach.py"]

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 1024 * 1024 * 1024  # 1GB

@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response


def allowed_video(filename: str) -> bool:
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_VIDEO_EXTENSIONS


def reset_workspace() -> None:
    for folder in [INPUT_DIR, FRAMES_DIR, PROCESSED_DIR]:
        if folder.exists():
            shutil.rmtree(folder)
        folder.mkdir(parents=True, exist_ok=True)

    if OUTPUT_FILE.exists():
        OUTPUT_FILE.unlink()


def run_pipeline() -> list[str]:
    logs: list[str] = []

    for script in PIPELINE_SCRIPTS:
        command = [sys.executable, str(BASE_DIR / script)]
        result = subprocess.run(
            command,
            cwd=BASE_DIR,
            capture_output=True,
            text=True,
            check=False,
        )

        logs.append(f"$ {' '.join(command)}")
        if result.stdout.strip():
            logs.append(result.stdout.strip())
        if result.stderr.strip():
            logs.append(result.stderr.strip())

        if result.returncode != 0:
            raise RuntimeError(f"{script} failed with exit code {result.returncode}")

    return logs


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/process-video")
def process_video():
    upload = request.files.get("video")
    if upload is None or not upload.filename:
        return jsonify({"success": False, "message": "Please choose a video file."}), 400

    filename = secure_filename(upload.filename)
    if not allowed_video(filename):
        return jsonify(
            {
                "success": False,
                "message": "Unsupported file type. Use mp4, avi, mov, or mkv.",
            }
        ), 400

    try:
        reset_workspace()
        input_path = INPUT_DIR / "input.mp4"
        upload.save(input_path)

        logs = run_pipeline()

        if not OUTPUT_FILE.exists():
            return jsonify(
                {
                    "success": False,
                    "message": "Pipeline finished but final_output.mp4 was not generated.",
                    "logs": logs,
                }
            ), 500

        return jsonify(
            {
                "success": True,
                "message": "Background removal complete.",
                "logs": logs,
                "output_url": url_for("download_output", t=int(time.time())),
            }
        )

    except Exception as exc:
        return jsonify(
            {
                "success": False,
                "message": str(exc),
            }
        ), 500


@app.get("/download/final_output.mp4")
def download_output():
    if not OUTPUT_FILE.exists():
        return jsonify({"success": False, "message": "Output file not found."}), 404

    return send_file(OUTPUT_FILE, as_attachment=True, download_name="final_output.mp4")


if __name__ == "__main__":
    app.run(debug=True)