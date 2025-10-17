import json
import os
import urllib.request

from dotenv import load_dotenv

from langbase import Langbase

load_dotenv()


def main():
    # Check if API keys are available
    langbase_api_key = os.getenv("LANGBASE_API_KEY")
    google_api_key = os.getenv("GOOGLE_API_KEY")

    if not langbase_api_key:
        print("❌ Missing LANGBASE_API_KEY in environment variables.")
        exit(1)

    if not google_api_key:
        print("❌ Missing GOOGLE_API_KEY in environment variables.")
        exit(1)

    langbase = Langbase(api_key=langbase_api_key)

    result = langbase.images.generate(
        prompt="A futuristic cityscape with flying cars and neon lights, cyberpunk style, highly detailed, 8k resolution",
        model="google:gemini-2.5-flash-image-preview",
        api_key=google_api_key,
    )

    # Extract image URL and download
    image_url = result["choices"][0]["message"]["images"][0]["image_url"]["url"]
    output_path = "generated_image_google.png"
    urllib.request.urlretrieve(image_url, output_path)
    print(f"Image generated and saved to: {output_path}")


if __name__ == "__main__":
    main()
