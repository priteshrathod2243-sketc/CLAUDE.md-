

import os
import requests
import subprocess

os.makedirs("output", exist_ok=True)

# Today's Gujarati script
with open("output/today_script.txt", encoding="utf-8") as f:
    script = f.read()

# Search Wikimedia Commons for a freely licensed image
api = "https://commons.wikimedia.org/w/api.php"
params = {
    "action": "query",
    "generator": "search",
    "gsrsearch": "Ramdev Pir",
    "gsrnamespace": 6,
    "gsrlimit": 10,
    "prop": "imageinfo",
    "iiprop": "url|extmetadata",
    "iiurlwidth": 1920,
    "format": "json"
}

headers = {
    "User-Agent": "RamapirVideoBot/1.0 (GitHub Actions)"
}
response = requests.get(
    api,
    params=params,
    headers=headers,
    timeout=30
)
pages = response.json().get("query", {}).get("pages", {})

chosen = None
for page in pages.values():
    info = page.get("imageinfo", [{}])[0]
    meta = info.get("extmetadata", {})
    license_name = meta.get("LicenseShortName", {}).get("value", "")
    if license_name and info.get("thumburl"):
        chosen = (info, meta, page.get("title", ""))
        break

if not chosen:
    raise RuntimeError("No suitable Wikimedia image found.")

info, meta, title = chosen
image = requests.get(info["thumburl"], timeout=30)
image.raise_for_status()

with open("output/ramapir.jpg", "wb") as f:
    f.write(image.content)

# Save image attribution
with open("output/attribution.txt", "w", encoding="utf-8") as f:
    f.write("Image: " + title + "\n")
    f.write("License: " + meta.get("LicenseShortName", {}).get("value", "") + "\n")
    f.write("Source: " + info.get("descriptionurl", "") + "\n")
    f.write("Artist: " + meta.get("Artist", {}).get("value", "") + "\n")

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

