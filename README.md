# AI Text Summarizer

FastAPI demo that condenses long passages into short, medium, or bullet summaries using the OpenAI API.

## Features
- `/summarize` endpoint accepts raw text plus preferred length preset.
- Returns clean summary text ready for dashboards, digests, or chatbots.
- Lightweight codebase (single file) and dependency list for quick deployment.

## Run Locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=sk-your-key
uvicorn main:app --reload
```

## Example
Request:
```bash
curl -X POST http://127.0.0.1:8000/summarize \
  -H "Content-Type: application/json" \
  -d '{
        "text": "Quarterly revenue grew 24% year over year thanks to self-serve upgrades...",
        "length": "bullet"
      }'
```
Response:
```json
{
  "summary": "- Revenue climbed 24% YoY driven by self-serve upgrades.\n- Expansion came mostly from EMEA and APAC.\n- Investing in onboarding trimmed churn to a record low."
}
```

## Future Ideas
- Add streaming responses for progressively longer articles.
- Provide auto-length detection based on input size.
- Include optional keywords extraction alongside the summary.
