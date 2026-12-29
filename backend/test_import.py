import sys
import os

# Add the backend directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("Testing backend imports...")

try:
    from main import app
    print("PASS main.py imports successfully")
    print(f"FastAPI app created: {app}")
except Exception as e:
    print(f"FAIL main.py import failed: {e}")
    import traceback
    traceback.print_exc()

try:
    from chatbot import RESUME, ask_llm
    print("PASS chatbot imports successfully")
    print(f"RESUME length: {len(RESUME)} characters")
except Exception as e:
    print(f"FAIL chatbot import failed: {e}")
    import traceback
    traceback.print_exc()