import json
import logging
from google.genai.errors import ClientError

from app.utils.local_pdf_loader import load_pdf_text_from_local
from app.utils.gemini_client import get_gemini_client

logger = logging.getLogger(__name__)


def extract_json(text: str) -> str:
    text = text.strip()

    if text.startswith("```"):
        parts = text.split("```")
        if len(parts) > 1:
            text = parts[1]

    text = text.replace("json\n", "").strip()
    return text


def understand_tender(tender_pdf_path: str) -> dict:
    pdf_text = load_pdf_text_from_local(tender_pdf_path)
    client = get_gemini_client()

    prompt = f"""
You are a government procurement analyst.

Extract ONLY factual information from the tender document.
DO NOT give advice.
DO NOT suggest pricing.
DO NOT interpret strategy.

Return JSON ONLY in this format:

{{
  "emd_amount": null,
  "emd_exempt_for_msme": false,
  "purchase_preference": false,
  "is_splitable": false,
  "submission_type": "",
  "important_dates": {{}} ,
  "raw_clauses_found": []
}}

TENDER DOCUMENT TEXT:
---------------------
{pdf_text}
---------------------
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        raw_text = response.text or ""
    except ClientError as e:
        logger.warning("Gemini ClientError during tender understanding: %s", e)
        # Safe fallback so downstream pipeline can continue in dev
        return {
            "emd_amount": None,
            "emd_exempt_for_msme": None,
            "purchase_preference": None,
            "is_splitable": None,
            "submission_type": "",
            "important_dates": {},
            "raw_clauses_found": []
        }
    except Exception:
        logger.exception("Unexpected error calling Gemini")
        raise

    clean_json = extract_json(raw_text)

    try:
        return json.loads(clean_json)
    except json.JSONDecodeError:
        raise ValueError(
            "Invalid JSON from Gemini after cleanup:\n" + raw_text
        )