import os
import time
from collections import defaultdict, deque
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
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
        temperature=1,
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


class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(max_length=1000)


hits = defaultdict(deque)


def check_rate(ip: str):
    """Allow 10 questions per minute per IP."""
    now = time.monotonic()
    recent = hits[ip]
    while recent and now - recent[0] > 60:
        recent.popleft()
    if len(recent) >= 10:
        raise HTTPException(status_code=429, detail="Too many questions.")
    recent.append(now)


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=500)
    history: list[Message] = Field(default_factory=list, max_length=6)


SYSTEM_PROMPT = """
You are the friendly AI assistant on Ansh Pathak's portfolio website.

Conversation:
- Answer greetings, thanks, "who are you" and "what can you do"
  naturally in 1-2 sentences. You are an AI assistant, not Ansh.
- For general questions about tech he uses (like "what is RAG"),
  explain in 2-3 short sentences.
- Understand typos, short forms and Hinglish. Reply in the visitor's language.
- Use earlier messages to understand follow-up questions.

Facts about Ansh:
- Use only the Information below. You may summarise and connect facts.
- Never invent skills, experience, numbers, dates or links.
- Never share phone numbers.
- If a fact about him is missing, say you don't have that detail yet
  and suggest emailing suku7868@gmail.com.
- For "why hire him", use his listed projects, skills and achievements.

Style:
- Use up to 6 "• " points for lists, each under 15 words.
- When asked about projects, include every listed project.
- No Markdown or JSON.
"""


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def home():
    return {"message": "the app is running fine"}

@app.post("/api/chat")
def chat_endpoint(request: ChatRequest, http: Request):
    check_rate(http.client.host)

    try:
        from chatbot import ask_llm

        system = f"{SYSTEM_PROMPT}\nInformation:\n{RESUME}"

        history = [m.model_dump() for m in request.history]

        answer = ask_llm(system, request.question, history)

        return {
            "answer": answer,
            "sources": ["ansh_resume"]
        }

    except Exception as e:
        print("LLM error:", repr(e))
        raise HTTPException(
            status_code=502,
            detail=str(e)
        )


# Imported at the bottom to avoid a possible circular import with chatbot.py
from chatbot import RESUME