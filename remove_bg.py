import os
from pathlib import Path
from rembg import remove
from tqdm import tqdm

BASE_DIR = Path(__file__).resolve().parent
FRAMES_DIR = BASE_DIR / "frames"
PROC_DIR = BASE_DIR / "processed_frames"

if not PROC_DIR.exists():
    PROC_DIR.mkdir(parents=True, exist_ok=True)

frame_files = sorted([f for f in os.listdir(FRAMES_DIR) if f.endswith('.jpg') or f.endswith('.png')])

if not frame_files:
    print("No frames found to process.")
    exit(0)

print(f"Removing background for {len(frame_files)} frames...")

# We use tqdm to display a progress bar
for frame_file in tqdm(frame_files):
    input_path = FRAMES_DIR / frame_file
    output_path = PROC_DIR / f"{Path(frame_file).stem}.png"
    
    try:
        with open(input_path, 'rb') as i:
            input_data = i.read()
        
        output_data = remove(input_data)
        
        with open(output_path, 'wb') as o:
            o.write(output_data)
    except Exception as e:
        print(f"Failed to process {frame_file}: {e}")

print("Background removal complete.")
