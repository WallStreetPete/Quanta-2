"""Test if the OpenAI key works for embeddings (vs. just being chat-quota-exhausted)."""
import openai

import os
key = os.environ.get("EMBEDDING_API_KEY") or os.environ.get("OPENAI_API_KEY")
if not key:
    raise SystemExit("set EMBEDDING_API_KEY or OPENAI_API_KEY in env")
c = openai.OpenAI(api_key=key)
try:
    r = c.embeddings.create(model="text-embedding-3-small", input="hello")
    print(f"[OK] got {len(r.data[0].embedding)}-dim vector. usage={r.usage}")
except Exception as e:
    print(f"[FAIL] {type(e).__name__}: {e}")
