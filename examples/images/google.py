import json
import os

from dotenv import load_dotenv

from langbase import Langbase

load_dotenv()


def main():
    # Check if API keys are available
    langbase_api_key = os.getenv("LANGBASE_API_KEY")
    google_api_key = os.getenv("GOOGLE_API_KEY")

    if not langbase_api_key:
        print("❌ LANGBASE_API_KEY is not set in environment variables")
        return

    if not google_api_key:
        print("❌ GOOGLE_API_KEY is not set in environment variables")
        print("Please add your Google API key to the .env file")
        return

    langbase = Langbase(api_key=langbase_api_key)

    try:
        result = langbase.images.generate(
            prompt="A futuristic cityscape with flying cars and neon lights, cyberpunk style, highly detailed, 8k resolution",
            model="google:gemini-2.5-flash-image-preview",
            api_key=google_api_key,
        )

        print("✅ Image generated successfully!")
        print("Generated images:", json.dumps(result, indent=2))

    except Exception as error:
        print(f"❌ Error generating image: {error}")


if __name__ == "__main__":
    main()
