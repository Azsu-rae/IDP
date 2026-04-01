
from dotenv import load_dotenv
import anthropic
import os

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_KEY"))

response = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Hello! Is this Sonnet 4.6?"}
    ]
)
print(response.content)
