"""Smoke test: hit Anthropic's OpenAI-compat endpoint with the project's .env."""
from pathlib import Path
import os
from dotenv import load_dotenv
import openai

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

client = openai.OpenAI(
    api_key=os.environ["OPENAI_API_KEY"],
    base_url=os.environ["OPENAI_BASE_URL"],
)

print(f"base_url: {client.base_url}")
print(f"model:    {os.environ['CHAT_MODEL']}")

resp = client.chat.completions.create(
    model=os.environ["CHAT_MODEL"],
    max_tokens=64,
    messages=[
        {"role": "user", "content": "Reply with exactly the word: ok"},
    ],
)
print("---")
print(resp.choices[0].message.content)
print("---")
print(f"usage: {resp.usage}")
