import httpx
import json
import os
from fastapi import APIRouter, HTTPException
from app.schemas import GrammarCheckRequest, GrammarCheckResponse
from dotenv import load_dotenv

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

router = APIRouter(tags=["AI"])

@router.post("/detect_grammar", response_model=GrammarCheckResponse)
async def detect_grammar(request: GrammarCheckRequest):
    prompt = f"""
    You are a strict English grammar teacher. Analyze this sentence: "{request.sentence}"

    Follow these rules:
    1. Detect the grammatical tense (e.g., Present Simple, Past Simple).
    2. Check if the sentence has grammatical errors.
    3. If there is an error, explain it clearly in Persian (Farsi).
    4. If the sentence is correct, explanation must be empty.

    Output ONLY a valid JSON object with this exact structure:
    {{
        "tense": "Name of the tense",
        "is_correct": true or false,
        "explanation": "توضیح فارسی یا خالی"
    }}
    """

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-oss-120b",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.0,
        "response_format": {"type": "json_object"}
    }

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=30.0
            )
            response.raise_for_status()
            
            result = response.json()
            ai_text = result["choices"][0]["message"]["content"]
            ai_response = json.loads(ai_text)

            return GrammarCheckResponse(
                tense=ai_response.get("tense", "نامشخص"),
                is_correct=ai_response.get("is_correct", False),
                explanation=ai_response.get("explanation", "")
            )

        except Exception as e:
            raise HTTPException(status_code=500, detail=f"خطا در ارتباط با هوش مصنوعی: {str(e)}")