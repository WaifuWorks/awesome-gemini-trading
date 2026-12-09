<sub>[Gemini for trading](README.md)</sub>

# Google Search grounding & Deep Research for trading

Static LLMs go stale the moment a Fed decision, earnings surprise, protocol exploit, or Polymarket resolution hits the wire. Gemini's built-in **Google Search grounding** and **Deep Research** give you live, source-cited context without paying for third-party search APIs.

## 1. Grounded catalyst & macro briefs

Enable the built-in `google_search` tool in the Interactions API when checking event risk before a rebalance or reviewing a prediction-market contract:

```python
from google import genai

client = genai.Client()
interaction = client.interactions.create(
    model="gemini-4-hydrogen",
    input=(
        "Summarize the next 14 days of macro catalysts (CPI, FOMC, major earnings) "
        "that could affect US equity volatility, with dates and sources."
    ),
    tools=[{"type": "google_search"}],
)
print(interaction.output_text)
```

## 2. Prediction-market base-rate research

For Polymarket / Kalshi markets (see [../onchain/prediction-markets.md](../onchain/prediction-markets.md)):
1. Feed Gemini the exact contract resolution criteria verbatim.
2. Turn on Google Search grounding to gather primary sources (court dockets, official press releases, polling aggregates, regulatory calendars).
3. Force Gemini to output:
   - Exact resolution edge cases (how the market could resolve NO even if headlines say YES).
   - Base rate from historical analogues.
   - A calibrated probability range (not a single overconfident number) and what new evidence would move it by >15%.

## 3. Research discipline

- **Always inspect citations:** Never trust an uncited macro number or date.
- **Separate research from execution:** Grounded search is for hypothesis generation and risk checks, never for triggering blind market orders on breaking headlines.
