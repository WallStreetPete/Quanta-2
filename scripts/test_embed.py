"""Does Anthropic OpenAI-compat support /v1/embeddings? Bet says no."""
from pathlib import Path
import os
from dotenv import load_dotenv
import openai

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

client = openai.OpenAI(
    api_key=os.environ["OPENAI_API_KEY"],
    base_url=os.environ["OPENAI_BASE_URL"],
)

try:
    r = client.embeddings.create(model="text-embedding-3-small", input="hello world")
    print(f"[OK] got {len(r.data[0].embedding)}-dim vector")
except Exception as e:
    print(f"[FAIL] {type(e).__name__}: {e}")
