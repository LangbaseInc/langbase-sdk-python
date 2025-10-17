import os
import urllib.request

from dotenv import load_dotenv

from langbase import Langbase

load_dotenv()


def main():
    # Check if API keys are available
    langbase_api_key = os.getenv("LANGBASE_API_KEY")
    openrouter_api_key = os.getenv("OPENROUTER_API_KEY")

    if not langbase_api_key:
        print("❌ Missing LANGBASE_API_KEY in environment variables.")
        exit(1)

    if not openrouter_api_key:
        print("❌ Missing OPENROUTER_API_KEY in environment variables.")
        exit(1)

    langbase = Langbase(api_key=langbase_api_key)

    result = langbase.images.generate(
        prompt="A majestic dragon soaring through clouds above a fantasy castle, epic fantasy art style, detailed scales and wings",
        model="openrouter:google/gemini-2.5-flash-image-preview",
        api_key=openrouter_api_key,
    )

    # Extract image URL and download
    image_url = result["choices"][0]["message"]["images"][0]["image_url"]["url"]
    output_path = "generated_image_openrouter.png"
    urllib.request.urlretrieve(image_url, output_path)
    print(f"Image generated and saved to: {output_path}")


if __name__ == "__main__":
    main()
