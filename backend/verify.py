"""Verify backend imports and functionality."""
from main import app
print("✅ Backend imported successfully")

from chatbot import client, RESUME
print("✅ Chatbot imported successfully")
print(f"✅ Resume data length: {len(RESUME)} characters")

print("\n✅ All backend imports verified!")
print("\nTo start the server, run:")
print("python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000")