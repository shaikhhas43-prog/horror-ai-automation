
import os
import re
import math
import random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from moviepy.editor import (
    VideoClip, ImageClip, AudioFileClip,
    CompositeVideoClip
)

os.makedirs("output", exist_ok=True)

W, H = 720, 1280

with open("output/story.txt", "r", encoding="utf-8") as f:
    story = f.read().strip()

audio = AudioFileClip("output/horror_voice.mp3")
duration = audio.duration

# Horror background
base = Image.new("RGB", (W, H), (5, 3, 12))
draw = ImageDraw.Draw(base)

for y in range(H):
    shade = int(8 + 15 * y / H)
    draw.line((0, y, W, y), fill=(shade, 0, shade + 8))

# Red horror moon
draw.ellipse((230, 170, 490, 430), fill=(65, 0, 12))

# Ghost shadow
draw.ellipse((245, 480, 475, 850), fill=(18, 18, 25))
draw.ellipse((220, 420, 500, 690), fill=(22, 22, 30))
draw.ellipse((290, 540, 325, 575), fill=(180, 0, 0))
draw.ellipse((395, 540, 430, 575), fill=(180, 0, 0))

base = base.filter(ImageFilter.GaussianBlur(3))

# Moving fog animation
def make_frame(t):
    frame = base.copy()
    fog = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fog)

    for i in range(12):
        x = int((i * 100 + t * 45) % (W + 300) - 150)
        y = 750 + i * 35
        r = 100 + int(25 * math.sin(t + i))
        fd.ellipse(
            (x-r, y-r//2, x+r, y+r//2),
            fill=(100, 100, 115, 35)
        )

    fog = fog.filter(ImageFilter.GaussianBlur(35))
    frame = Image.alpha_composite(frame.convert("RGBA"), fog)

    # Flickering red light
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    alpha = int(25 + 20 * abs(math.sin(t * 2)))
    gd.ellipse((170, 100, 550, 480), fill=(180, 0, 0, alpha))
    glow = glow.filter(ImageFilter.GaussianBlur(80))
    frame = Image.alpha_composite(frame, glow)

    return np.array(frame.convert("RGB"))

background = VideoClip(
    make_frame,
    duration=duration
)

# Subtitles
sentences = [
    s.strip() for s in re.split(r'(?<=[.!?])\s+', story)
    if s.strip()
]

total_words = sum(len(s.split()) for s in sentences) or 1
subtitle_clips = []

try:
    font = ImageFont.truetype(
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        38
    )
except:
    font = ImageFont.load_default()

start = 0

for sentence in sentences:
    words = len(sentence.split())
    segment = duration * words / total_words

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    lines = []
    current = ""

    for word in sentence.split():
        test = (current + " " + word).strip()
        if d.textbbox((0, 0), test, font=font)[2] < 630:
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
        fill=(0, 0, 0, 220)
    )

    for i, line in enumerate(lines):
        d.text(
            (45, top + 20 + i * 52),
            line,
            font=font,
            fill="white"
        )

    subtitle_clips.append(
        ImageClip(np.array(img))
        .set_start(start)
        .set_duration(segment)
    )

    start += segment

final = CompositeVideoClip(
    [background] + subtitle_clips,
    size=(W, H)
).set_audio(audio)

final.write_videofile(
    "output/horror_short.mp4",
    fps=24,
    codec="libx264",
    audio_codec="aac",
    preset="ultrafast"
)

print("Animated Horror Video Created!")
