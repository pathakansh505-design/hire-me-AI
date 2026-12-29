import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
from pydantic import BaseModel, Field
from pypdf import PdfReader


def extract_text_from_pdf(pdf_path: str) -> str:
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text


class Resume(BaseModel):
    name: str
    email: str
    phone: str
    education: str
    experience: str
    skills: list[str]
    projects: list[str]


def extract_resume(client: Groq, resume_text: str) -> Resume:
    system_prompt = f"""Extract structured information from the resume and return valid JSON matching this schema:
{Resume.model_json_schema()}

Resume:
{resume_text}
"""
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": "Extract the resume details in JSON format."},
        ],
        temperature=0,
    )
    result = response.choices[0].message.content
    if not result:
        raise ValueError("The AI returned an empty response.")

    result = result.strip()
    result = result.removeprefix("```json").removeprefix("```")
    result = result.removesuffix("```").strip()
    return Resume.model_validate_json(result)


load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=500)


SYSTEM_PROMPT = """
You are Ansh's portfolio assistant. Use only the information provided.

Format:
- Maximum  7 bullet points, each starting with "• " on its own line.
- Maximum 15 words per point.
- No intro, no closing line, no Markdown, no JSON.

Truth:
- If the answer is not clearly in the information, reply exactly:
  I don't know. That isn't in Ansh's profile.
- Never guess, assume or add skills, numbers, dates or links.
- Don't share phone numbers.
"""


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def home():
    return {"message": "the app is running fine"}


@app.post("/api/chat")
def chat_endpoint(request: ChatRequest):
    from chatbot import ask_llm

    prompt = f"Information:\n{RESUME}\n\nQuestion: {request.question}"
    try:
        answer = ask_llm(SYSTEM_PROMPT, prompt)
    except Exception as e:
        print("LLM error:", e)
        raise HTTPException(status_code=502, detail="The assistant is unavailable.")

    return {"answer": answer, "sources": ["ansh_resume"]}


# Imported at the bottom to avoid a possible circular import with chatbot.py
from chatbot import RESUME