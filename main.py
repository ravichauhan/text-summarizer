from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI(title="AI Text Summarizer", version="1.0.0")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class SummarizeRequest(BaseModel):
    text: str
    length: str = "short"  # accepted values: short, medium, bullet


class SummarizeResponse(BaseModel):
    summary: str


PROMPT_TEMPLATE = (
    "You summarize content for busy readers. Provide a {length} summary of the text below.\n"
    "- short: <= 2 sentences\n"
    "- medium: <= 4 sentences\n"
    "- bullet: bullet list of 3 items\n"
    "Text: {text}\n"
)


@app.post("/summarize", response_model=SummarizeResponse)
async def summarize(payload: SummarizeRequest):
    if not payload.text.strip():
        raise HTTPException(status_code=400, detail="Input text cannot be empty")
    if not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(status_code=500, detail="Missing OPENAI_API_KEY")

    prompt = PROMPT_TEMPLATE.format(length=payload.length, text=payload.text.strip())

    try:
        completion = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt,
            temperature=0.3,
        )
    except Exception as exc:  # pragma: no cover - demo error bubble
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    summary = completion.output[0].content[0].text.strip()
    return SummarizeResponse(summary=summary)


@app.get("/")
async def root():
    return {"message": "POST /summarize with {text, length}"}
