
import asyncio
import edge_tts
import os

with open("output/today_script.txt", "r", encoding="utf-8") as f:
    TEXT = f.read()

VOICE = "gu-IN-NiranjanNeural"

async def main():
    os.makedirs("output", exist_ok=True)
    communicate = edge_tts.Communicate(TEXT, VOICE)
    await communicate.save("output/ramapir-voice.mp3")
    print("Gujarati voice created successfully!")

asyncio.run(main())
