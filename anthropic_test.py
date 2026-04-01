from dotenv import load_dotenv
import anthropic
import base64
import os

imgpth = "~/datasets/Moh_s/scolarity_filtered.jpg"

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_KEY"))

# Read and encode image
with open("image.png", "rb") as f:
    image_data = base64.b64encode(f.read()).decode("utf-8")

response = client.messages.create(
    model="claude-3-opus-20240229",  # or another Claude model
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": "image/png",
                        "data": image_data,
                    },
                },
                {
                    "type": "text",
                    "text": "Describe this image."
                }
            ],
        }
    ],
)

print(response.content)
