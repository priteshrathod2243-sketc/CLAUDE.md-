

import os
import requests
import subprocess

os.makedirs("output", exist_ok=True)

# Today's Gujarati script
with open("output/today_script.txt", encoding="utf-8") as f:
    script = f.read()

# Search Wikimedia Commons for a freely licensed image

# Create a background image for Ramapir video
subprocess.run([
    "ffmpeg", "-y",
    "-f", "lavfi",
    "-i", "color=c=0x241044:s=1920x1080",
    "-frames:v", "1",
    "output/ramapir.jpg"
], check=True)

with open("output/attribution.txt", "w", encoding="utf-8") as f:
    f.write("Generated background for Ramapir video.")
# Prepare Gujarati text
with open("output/video_text.txt", "w", encoding="utf-8") as f:
    f.write("જય રામાપીર!  " + script.replace("\n", " "))

# Create vertical and horizontal videos
for name, size in [
    ("ramapir-shorts.mp4", "1080:1920"),
    ("ramapir-youtube.mp4", "1920:1080")
]:
    width, height = map(int, size.split(":"))
    vf = (
        f"scale={width}:{height}:force_original_aspect_ratio=increase,"
        f"crop={width}:{height},"
        "drawtext=fontfile=/usr/share/fonts/truetype/noto/"
        "NotoSansGujarati-Regular.ttf:"
        "textfile=output/video_text.txt:"
        "fontcolor=white:fontsize=48:"
        "x=(w-text_w)/2:y=h*0.78:"
        "box=1:boxcolor=black@0.5:boxborderw=20"
    )

    subprocess.run([
        "ffmpeg", "-y",
        "-loop", "1", "-i", "output/ramapir.jpg",
        "-i", "output/ramapir-voice.mp3",
        "-vf", vf,
        "-af", "apad",
        "-t", "30",
        "-r", "30",
        "-pix_fmt", "yuv420p",
        "-c:v", "libx264",
        "-c:a", "aac",
        f"output/{name}"
    ], check=True)

print("Both Ramapir videos created!")

