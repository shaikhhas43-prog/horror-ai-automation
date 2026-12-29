import os
import time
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

    for attempt in range(4):
        try:
            print(f"Generating story... Attempt {attempt + 1}")

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            story = response.text

            if not story:
                raise ValueError("Empty story received")

            os.makedirs("output", exist_ok=True)

            with open("output/story.txt", "w", encoding="utf-8") as file:
                file.write(story)

            print("HORROR STORY GENERATED SUCCESSFULLY!")
            print(story)
            return

        except Exception as error:
            print(f"Attempt failed: {error}")

            if attempt == 3:
                raise

            time.sleep(10 * (2 ** attempt))

if __name__ == "__main__":
    generate_horror_story()
