import base64
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)


def encode_image(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def analyze_image(image_path: str) -> str:
    """
    Analyze an uploaded image and return a concise description.
    """

    image_base64 = encode_image(image_path)
    
    try:

        response = client.chat.completions.create(
            model="qwen/qwen2.5-vl-72b-instruct",
            messages=[
                {
                    "role": "system",
                    "content": (
                            """
                            You are an AI vision assistant for an e-commerce customer support system.

                            Your task is to objectively describe the uploaded image.

                            If present, identify:

                            - product damage
                            - shipping damage
                            - visible defects
                            - receipts
                            - invoices
                            - order labels
                            - screenshots
                            - error messages

                            Extract any readable text.

                            Do not guess information that cannot be seen.
                            """
                    ),
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "Describe this image for customer support.",
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_base64}"
                            },
                        },
                    ],
                },
            ],
            temperature=0,
        )

        print("===== IMAGE DESCRIPTION =====")
        return response.choices[0].message.content
    
    except Exception as e:

        print(f"Vision Error: {e}")

        return ""   