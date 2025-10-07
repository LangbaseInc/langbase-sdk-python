import os

from dotenv import load_dotenv

from langbase import Langbase

load_dotenv()


def main():
    # Check if API keys are available
    langbase_api_key = os.getenv("LANGBASE_API_KEY")
    openrouter_api_key = os.getenv("OPENROUTER_API_KEY")

    if not langbase_api_key:
        print("❌ LANGBASE_API_KEY is not set in environment variables")
        return

    if not openrouter_api_key:
        print("❌ OPENROUTER_API_KEY is not set in environment variables")
        print("Please add your OpenRouter API key to the .env file")
        return

    langbase = Langbase(api_key=langbase_api_key)

    try:
        result = langbase.images.generate(
            prompt="A majestic dragon soaring through clouds above a fantasy castle, epic fantasy art style, detailed scales and wings",
            model="openrouter:google/gemini-2.5-flash-image-preview",
            api_key=openrouter_api_key,
        )

        print("✅ Image generated successfully via OpenRouter!")
        print("Generated images:", result)

    except Exception as error:
        print(f"❌ Error generating image: {error}")
        print("Note: Make sure you have a valid OpenRouter API key and credits")


if __name__ == "__main__":
    main()
