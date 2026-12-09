<sub>[Gemini for trading](README.md)</sub>

# Multimodal quant research with Gemini

One of Gemini's biggest advantages over text-only workflows is **native multimodal ingestion**: you can pass full SEC filings (up to 1,000 PDF pages), earnings-call audio or video recordings, and raw price/orderbook chart screenshots directly into the model with zero OCR or transcription glue.

## 1. Full 10-K / 10-Q PDF analysis

Upload a filing once via the Gemini File API and ask for structured risk-factor diffs, accounting red flags, or segment-level revenue tables:

```python
from google import genai
from pydantic import BaseModel, Field

class FilingSignals(BaseModel):
    ticker: str
    guidance_tone: str = Field(description="bullish, neutral, or cautious")
    new_risk_factors: list[str]
    accounting_red_flags: list[str]
    key_catalysts: list[str]

client = genai.Client()
pdf = client.files.upload(file="10k_filing.pdf")

interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=[
        {"type": "document", "uri": pdf.uri, "mime_type": "application/pdf"},
        {"type": "text", "text": "Extract new risk factors, accounting red flags, and upcoming catalysts."},
    ],
    response_format={
        "type": "text",
        "mime_type": "application/json",
        "schema": FilingSignals.model_json_schema(),
    },
)
print(FilingSignals.model_validate_json(interaction.output_text))
```

## 2. Earnings-call audio & video (tone + timestamps)

Text transcripts strip out hesitation, defensive tone, and awkward pauses during Q&A. Upload the earnings call `.mp3` or `.mp4` directly and ask Gemini to timestamp exact moments where management hedged or dodged an analyst question:

```bash
python code/gemini_research.py analyze earnings_q4.mp3 --prompt "List every timestamp (MM:SS) where management hedged on margins or guidance."
```

## 3. Chart & market-structure sanity checks

Pass a clean PNG export of your equity curve, drawdown chart, and rolling Sharpe ratio alongside your strategy code. Ask Gemini to act as a hostile PM and flag regime dependence (e.g., "all returns came from 2020-2021") that summary statistics hide.

## Guardrails for multimodal research

- **Verify every number in Python:** Never trade directly off an LLM-extracted financial ratio without checking it against structured financial data.
- **Avoid look-ahead in historical tests:** If you backtest filing or earnings sentiment, strictly use the SEC filing timestamp (`filed_at`), never the fiscal quarter end date.
