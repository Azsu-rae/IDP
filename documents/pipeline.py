import base64
import mimetypes
import os

import anthropic
from dotenv import load_dotenv

from output_formats import DocumentResult
from prompts import prompt

load_dotenv()

SUPPORTED_IMAGE_TYPES = {"image/jpeg", "image/png", "image/gif", "image/webp"}


def process_document(file) -> DocumentResult:
    content = file.read()
    encoded = base64.b64encode(content).decode("utf-8")

    name = getattr(file, 'name', 'document.jpg')
    media_type, _ = mimetypes.guess_type(name)
    if not media_type:
        media_type = "image/jpeg"

    if media_type == "application/pdf":
        file_block = {
            "type": "document",
            "source": {
                "type": "base64",
                "media_type": "application/pdf",
                "data": encoded,
            },
        }
    else:
        if media_type not in SUPPORTED_IMAGE_TYPES:
            media_type = "image/jpeg"
        file_block = {
            "type": "image",
            "source": {
                "type": "base64",
                "media_type": media_type,
                "data": encoded,
            },
        }

    client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_KEY"))
    response = client.messages.parse(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        messages=[
            {
                "role": "user",
                "content": [
                    file_block,
                    {"type": "text", "text": prompt},
                ],
            }
        ],
        output_format=DocumentResult,
    )

    return response.parsed_output
