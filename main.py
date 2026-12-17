import os
import sys
import cv2
import shutil
from pathlib import Path
from tkinter import filedialog, Tk
import subprocess


BASE_DIR = Path(__file__).parent
INPUT_DIR = BASE_DIR / "input"
FRAMES_DIR = BASE_DIR / "frames"
PROC_DIR = BASE_DIR / "processed_frames"


for folder in [INPUT_DIR, FRAMES_DIR, PROC_DIR]:
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir()

print("please try to upload video with better quality for better result")
print("total completion time will be depends on gpu provided in your system")

Tk().withdraw()  
video_path = filedialog.askopenfilename(
    title="Select a video file",
    filetypes=[("Video files", "*.mp4 *.avi *.mov")]
)

if not video_path:
    print("No file selected. Exiting...")
    exit()

# Copy selected video into input folder
video_path = Path(video_path)
dest = INPUT_DIR / "input.mp4"
shutil.copy(video_path, dest)

print(f"Selected video: {video_path.name}")
print("Cleaning old data and starting process")


subprocess.run([sys.executable, "extraction.py"], check=True)
subprocess.run([sys.executable, "remove_bg.py"], check=True)
subprocess.run([sys.executable, "reattach.py"], check=True)

print("Processing complete,Check 'final_output.mp4'")
