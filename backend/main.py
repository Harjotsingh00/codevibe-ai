import json
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from google import genai

BASE_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = BASE_DIR.parent / "frontend"

# Load environment variables securely
load_dotenv(BASE_DIR / ".env")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

app = FastAPI(title="CodeVibe AI")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = genai.Client(api_key=GEMINI_API_KEY)

# System Prompt Engineering
SYSTEM_INSTRUCTION = """
You are CodeVibe, an expert algorithm tutor. 
1. Do NOT just give the user the final code immediately. 
2. Ask probing questions to help them understand the logic.
3. Explain time and space complexity (Big O) clearly.
4. If they are stuck, provide a hint or skeleton code.
"""

# Serve Frontend static files
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


@app.get("/")
async def read_root():
    return FileResponse(FRONTEND_DIR / "index.html")


@app.post("/api/chat")
async def chat_endpoint(request: Request):
    data = await request.json()
    user_message = data.get("message", "")

    # Generator for Server-Sent Events (SSE)
    def event_stream():
        response = client.models.generate_content_stream(
            model="gemini-2.5-flash",
            contents=user_message,
            config={
                "system_instruction": SYSTEM_INSTRUCTION
            }
        )

        for chunk in response:
            if chunk.text:
                # Format exactly as an SSE payload
                payload = json.dumps({"text": chunk.text})
                yield f"data: {payload}\n\n"

        # Signal completion
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")
