import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables")

client = Groq(api_key=api_key)
model = "openai/gpt-oss-120b"

# Same file the website content comes from
CONTEXT_FILE = Path(__file__).resolve().parent.parent / "frontend" / "context.md"
RESUME = CONTEXT_FILE.read_text(encoding="utf-8")


def ask_llm(sys_prompt, user_prompt, history=()):
    """Send the system and user prompts to Groq and return the reply text."""
    messages = [
        {"role": "system", "content": sys_prompt},
        *history,
        {"role": "user", "content": user_prompt},
    ]
    response = client.chat.completions.create(model=model, messages=messages, temperature=1)
    return response.choices[0].message.content