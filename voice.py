
import asyncio
import os
import edge_tts

async def main():
    with open("output/story.txt", "r", encoding="utf-8") as f:
        story = f.read()

    os.makedirs("output", exist_ok=True)

    voice = "hi-IN-MadhurNeural"

    communicate = edge_tts.Communicate(
        story,
        voice
    )

    await communicate.save("output/horror_voice.mp3")

    print("Hindi horror voice created!")

if __name__ == "__main__":
    asyncio.run(main())
  
