import json
import os

from dotenv import load_dotenv

from langbase import Langbase

load_dotenv()


def main():
    # Check if API keys are available
    langbase_api_key = os.getenv("LANGBASE_API_KEY")
    together_api_key = os.getenv("TOGETHER_API_KEY")

    if not langbase_api_key:
        print("❌ LANGBASE_API_KEY is not set in environment variables")
        return

    if not together_api_key:
        print("❌ TOGETHER_API_KEY is not set in environment variables")
        print("Please add your Together API key to the .env file")
        return

    langbase = Langbase(api_key=langbase_api_key)

    try:
        result = langbase.images.generate(
            prompt="A serene mountain landscape at sunset with a crystal clear lake reflecting the sky",
            model="together:black-forest-labs/FLUX.1-schnell-Free",
            width=1024,
            height=1024,
            n=1,
            api_key=together_api_key,
        )

        if (
            not result.get("choices", [{}])[0]
            .get("message", {})
            .get("images", [{}])[0]
            .get("image_url", {})
            .get("url")
        ):
            print("❌ Image generation did not return an image. Full response:", result)
            return

        print("✅ Image generated successfully!")
        print(json.dumps(result, indent=2))

    except Exception as error:
        print(f"❌ Error generating image: {error}")


if __name__ == "__main__":
    main()
