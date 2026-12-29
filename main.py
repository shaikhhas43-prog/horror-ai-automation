import os
from google import genai

def generate_horror_story():
    api_key = os.environ.get("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing")

    client = genai.Client(api_key=api_key)

    prompt = """
    Write a 60-second original horror story in simple Hindi.
    Start with a shocking hook in the first 2 seconds.
    Make it suspenseful and scary.
    End with an unexpected twist.
    Write in Roman Hindi.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    story = response.text

    os.makedirs("output", exist_ok=True)

    with open("output/story.txt", "w", encoding="utf-8") as file:
        file.write(story)

    print(story)

if __name__ == "__main__":
    generate_horror_story()
