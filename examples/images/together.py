import os

import requests
from dotenv import load_dotenv

from langbase import Langbase

load_dotenv()


def main():
    # Check if API keys are available
    langbase_api_key = os.getenv("LANGBASE_API_KEY")
    together_api_key = os.getenv("TOGETHER_API_KEY")

    if not langbase_api_key:
        print("❌ Missing LANGBASE_API_KEY in environment variables.")
        exit(1)

    if not together_api_key:
        print("❌ Missing TOGETHER_API_KEY in environment variables.")
        exit(1)

    langbase = Langbase(api_key=langbase_api_key)

    result = langbase.images.generate(
        prompt="A serene mountain landscape at sunset with a crystal clear lake reflecting the sky",
        model="together:black-forest-labs/FLUX.1-schnell-Free",
        width=1024,
        height=1024,
        n=1,
        api_key=together_api_key,
    )

    # Extract image URL and download
    image_url = result["choices"][0]["message"]["images"][0]["image_url"]["url"]
    output_path = "generated_image_together.png"
    response = requests.get(image_url, headers={"User-Agent": "Mozilla/5.0"})
    response.raise_for_status()

    with open(output_path, "wb") as f:
        f.write(response.content)

    print(f"Image generated and saved to: {output_path}")


if __name__ == "__main__":
    main()
