"""Test what happens with a long system + user prompt under the actual code path."""
from pathlib import Path
import os
from dotenv import load_dotenv
import openai

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

client = openai.OpenAI(
    api_key=os.environ["OPENAI_API_KEY"],
    base_url=os.environ["OPENAI_BASE_URL"],
)
model = os.environ["CHAT_MODEL"]
print(f"model = {model}")

# Simulate the actual framework call: long system + user, stream=True, no response_format.
long_system = "You are a senior quantitative researcher. " * 200
long_user = "Evaluate the following factor and return your assessment as JSON. " * 100

try:
    stream = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": long_system},
            {"role": "user", "content": long_user},
        ],
        max_tokens=4000,
        temperature=0.7,
        seed=42,
        frequency_penalty=0.0,
        presence_penalty=0.0,
        stream=True,
    )
    text = ""
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            text += chunk.choices[0].delta.content
    print(f"[OK] {len(text)} chars: {text[:200]!r}...")
except Exception as e:
    print(f"[FAIL] {type(e).__name__}: {e}")

# Try with versioned model id
print()
print("Trying versioned IDs:")
for m in ["claude-sonnet-4-5-20250929", "claude-sonnet-4-5", "claude-sonnet-4-6-20251015"]:
    try:
        r = client.chat.completions.create(
            model=m, messages=[{"role": "user", "content": "ok"}], max_tokens=8,
        )
        print(f"[OK]   {m}")
    except Exception as e:
        print(f"[FAIL] {m}: {type(e).__name__}: {str(e)[:160]}")
