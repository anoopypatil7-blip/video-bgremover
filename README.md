# AI Video Background Remover (Flask + Vue)

This app adds a web UI on top of your existing pipeline:
1. `extraction.py`
2. `remove_bg.py`
3. `reattach.py`

## Setup

```powershell
# Activate your virtual environment first
.\venv\Scripts\Activate.ps1

pip install -r reqirements.txt
```

## Run

```powershell
python app.py
```

Open: `http://127.0.0.1:5000`

## How it works

- Upload a video (`mp4`, `avi`, `mov`, `mkv`) from the web page.
- Flask saves it as `input/input.mp4`.
- Backend runs your existing scripts in sequence.
- Download the generated `final_output.mp4`.