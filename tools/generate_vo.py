
import asyncio
import edge_tts
import os

TEXT = """
જય રામાપીર 🙏
જય રણુજાના ધણી રામાપીર.
જેના હૃદયમાં રામાપીરનું નામ છે,
તેના જીવનમાં આશાની જ્યોત સદાય રહે છે.
બોલો જય રામાપીર!
"""

VOICE = "gu-IN-NiranjanNeural"

async def main():
    os.makedirs("output", exist_ok=True)
    communicate = edge_tts.Communicate(
        TEXT, VOICE
    )
    await communicate.save("output/ramapir-voice.mp3")
    print("Gujarati voice created successfully!")

asyncio.run(main())
