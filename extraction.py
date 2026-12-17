import os
import cv2

video_path=r"C:\Users\saran\ai bg remover project\input\input.mp4"
cap = cv2.VideoCapture(video_path)
if not os.path.exists("frames"):
    os.makedirs("frames")

frame_count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_filename = f"frames/frame_{frame_count:04d}.jpg"
    cv2.imwrite(frame_filename,frame)
    frame_count +=1

cap.release()
print(f"extracted {frame_count} frames into 'frames' folder.")


