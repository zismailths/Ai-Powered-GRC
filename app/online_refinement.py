"""​‌​‌​​​​​‌​​​‌‌​​​‌‌​‌‌​​​‌​‌​‌​​‌​​‌‌‌‌​‌​​​‌​​​​‌‌​‌‌‌​​‌‌‌​‌​​​‌‌​‌‌​​​‌‌​‌​‌​​‌‌​​​‌
app/online_refinement.py
Online expert refinement using Google Gemini.
Receives local gap findings and returns a structured compliance verdict.
"""
import json
import time
from google import genai

# Import centralized config
try:
    from . import config
except ImportError:
    import config

client = genai.Client()

def refine(requirement_name: str, requirement_desc: str,
           local_gaps: str, policy_evidence: str, retries: int = 3) -> dict:
    """
    Call Gemini to produce a structured compliance audit result.
    Returns a dict with: status, score, gaps, recommendation, rationale, references.
    """
    prompt = f"""
You are a Lead GRC Auditor. Produce a concise, evidence-based compliance report.

### CONTEXT
- REQUIREMENT : {requirement_name} — {requirement_desc}
- LOCAL FINDINGS: {local_gaps}
- POLICY EVIDENCE: {policy_evidence}

### OUTPUT RULES
1. STATUS  : one of [COMPLIANT | PARTIALLY COMPLIANT | NON-COMPLIANT]
2. SCORE   : 0.00 – 1.00
3. GAPS    : bullet list (1–3 items). Each item starts with "•". Be specific.
4. RECOMMENDATION: numbered action steps (1–3). Concise, imperative tone.
5. RATIONALE: one sentence verdict citing evidence.
6. REFERENCES: list framework clause IDs and policy section names used.

### JSON FORMAT
{{
  "status": "...",
  "score": 0.0,
  "gaps": ["• ...", "• ..."],
  "recommendation": ["1. ...", "2. ..."],
  "rationale": "...",
  "references": ["ISO 27001: ...", "Policy Section: ..."]
}}
"""

    for attempt in range(retries):
        try:
            time.sleep(2)   # polite rate-limit buffer
            response = client.models.generate_content(
                model=config.GEMINI_MODEL,
                contents=prompt,
                config={"response_mime_type": "application/json"}
            )
            data = json.loads(response.text)
            # Normalise recommendation to list
            if isinstance(data.get("recommendation"), str):
                data["recommendation"] = [data["recommendation"]]
            return data

        except Exception as exc:
            err = str(exc)
            if "429" in err and attempt < retries - 1:
                wait = (attempt + 1) * 15
                print(f"      Online  -> [RATE LIMIT] retrying in {wait}s ...", end="\r")
                time.sleep(wait)
            else:
                return {
                    "status": "ERROR",
                    "score": 0.0,
                    "gaps": [f"• Online refinement failed: {err[:120]}"],
                    "recommendation": ["1. Check API key and quota.", "2. Retry later or switch to Offline mode."],
                    "rationale": f"Gemini call failed after {attempt + 1} attempt(s).",
                    "references": []
                }
