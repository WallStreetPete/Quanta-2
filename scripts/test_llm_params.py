"""Isolate which OpenAI-format param Anthropic rejects with 404."""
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
messages = [{"role": "user", "content": "Respond with: ok"}]

def attempt(label, **extra):
    try:
        r = client.chat.completions.create(model=model, messages=messages, max_tokens=16, **extra)
        print(f"[OK]   {label}: {r.choices[0].message.content!r}")
    except Exception as e:
        print(f"[FAIL] {label}: {type(e).__name__}: {e}")

attempt("baseline")
attempt("with stream=True", stream=True)
attempt("with seed=42", seed=42)
attempt("with frequency_penalty=0", frequency_penalty=0.0)
attempt("with presence_penalty=0", presence_penalty=0.0)
attempt("with temperature=0.7", temperature=0.7)
attempt("with response_format=json_object", response_format={"type": "json_object"})
attempt("with all framework params", stream=True, seed=42, temperature=0.7,
        frequency_penalty=0.0, presence_penalty=0.0)
