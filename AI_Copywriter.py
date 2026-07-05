import os
import google.generativeai as genai
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("❌ API Key not found in .env file.")
    exit()


genai.configure(api_key=API_KEY)


model = genai.GenerativeModel("gemini-2.5-flash")


print("=" * 60)
print("Automated Copywriting & Tone Transformer")
print("=" * 60)

product_name = input("Enter Product Name: ")
description = input("Enter Product Description: ")
platform = input("Choose Platform (Instagram / LinkedIn / Email): ")
tone = input("Choose Tone (Professional / Friendly / Luxury / Funny / Casual): ")


prompt = f"""
You are an expert marketing copywriter.

Generate a marketing copy using the following details.

Product Name:
{product_name}

Description:
{description}

Platform:
{platform}

Tone:
{tone}

Requirements:
- Write in the selected tone.
- Optimize for the selected platform.
- Add emojis only if appropriate.
- End with a strong call-to-action.
- Keep the content engaging and professional.
"""


try:
    response = model.generate_content(
        prompt,
        generation_config={
            "temperature": 0.7,
            "top_p": 0.9
        }
    )

    print("\n" + "=" * 60)
    print("Generated Marketing Copy")
    print("=" * 60)
    print(response.text)

except Exception as e:
    print("❌ Error:", e)