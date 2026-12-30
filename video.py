import os
import re
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from moviepy.editor import ImageClip, AudioFileClip, CompositeVideoClip

os.makedirs("output", exist_ok=True)

W, H = 720, 1280

with open("output/story.txt", "r", encoding="utf-8") as f:
    story = f.read().strip()

audio = AudioFileClip("output/horror_voice.mp3")
duration = audio.duration

# Dark horror background
bg = Image.new("RGB", (W, H), (8, 5, 15))
draw = ImageDraw.Draw(bg)

for y in range(H):
    shade = int(8 + 18 * y / H)
    draw.line((0, y, W, y), fill=(shade, 0, shade + 5))

draw.ellipse((180, 250, 550, 620), fill=(45, 0, 10))
draw.rectangle((0, 900, W, H), fill=(3, 3, 8))
bg.save("output/background.png")

background = ImageClip("output/background.png").set_duration(duration)

# Split story into subtitle sentences
sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', story) if s.strip()]
total_words = sum(len(s.split()) for s in sentences) or 1

clips = [background]
start = 0

try:
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 38)
except:
    font = ImageFont.load_default()

for sentence in sentences:
    words = len(sentence.split())
    segment = duration * words / total_words

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    lines = []
    current = ""

    for word in sentence.split():
        test = (current + " " + word).strip()
        if d.textbbox((0, 0), test, font=font)[2] < 650:
            current = test
        else:
            if current:
                lines.append(current)
            current = word

    if current:
        lines.append(current)

    box_height = max(110, len(lines) * 52 + 40)
    top = 1020 - box_height // 2
    d.rounded_rectangle(
        (25, top, 695, top + box_height),
        radius=20,
        fill=(0, 0, 0, 210)
    )

    for i, line in enumerate(lines):
        d.text((45, top + 20 + i * 52), line, font=font, fill="white")

    subtitle = ImageClip(np.array(img)).set_start(start).set_duration(segment)
    clips.append(subtitle)
    start += segment

final = CompositeVideoClip(clips, size=(W, H))
final = final.set_audio(audio)

final.write_videofile(
    "output/horror_short.mp4",
    fps=24,
    codec="libx264",
    audio_codec="aac"
)

print("Horror Short Video Created!")
