import cv2
import os

def frames_to_video(frames_folder, output_file, fps=30):
    frames = [f for f in os.listdir(frames_folder) if f.endswith(".png")]
    frames.sort()

    if not frames:
        print("No frames found in the folder!")
        return

    # Read first frame to get size
    first_frame = cv2.imread(os.path.join(frames_folder, frames[0]))
    height, width, layers = first_frame.shape
    size = (width, height)

    out = cv2.VideoWriter(output_file, cv2.VideoWriter_fourcc(*'mp4v'), fps, size)

    for i, frame in enumerate(frames):
        img = cv2.imread(os.path.join(frames_folder, frame))
        out.write(img)
        print(f"Writing frame {i+1}/{len(frames)}")

    out.release()
    print(f"Video saved at {output_file}")


if __name__ == "__main__":
    frames_to_video(
        r"C:\Users\saran\ai bg remover project\processed_frames",
        r"C:\Users\saran\ai bg remover project\final_output.mp4",
        fps=30
    )
