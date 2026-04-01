
from dotenv import load_dotenv
import anthropic
import base64
import os

import prompts
import output_formats

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_KEY"))

imgpth = os.path.expanduser("~/datasets/Moh_s/filtered/scolarity.jpg")

with open(imgpth, "rb") as f:
    image_data = base64.b64encode(f.read()).decode("utf-8")

response = client.messages.parse(
    model="claude-sonnet-4-6",  # or another Claude model
    max_tokens=2048,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/jpeg",
                        "data": image_data,
                    },
                },
                {
                    "type": "text",
                    "text": prompts.prompt,
                }
            ],
        }
    ],
    output_format=output_formats.DocumentResult,
)

print(response.parsed_output)
