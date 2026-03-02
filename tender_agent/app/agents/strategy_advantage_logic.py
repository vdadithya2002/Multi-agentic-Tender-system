import json
from app.utils.gemini_client import get_gemini_client


def generate_bidding_strategy(
    msme_profile: dict,
    tender_summary: dict,
    tender_understanding: dict
) -> dict:
    """
    Combines MSME profile, tender metadata, and extracted clauses
    to generate a bidding strategy using Gemini 2.5 Flash.
    """

    client = get_gemini_client()

    prompt = f"""
You are a senior Indian government procurement strategist.

You understand:
- MSME Act
- Public Procurement Policy for MSEs
- L1 + 15% purchase preference rule
- EMD exemption for MSMEs
- Class I / Class II local supplier rules
- Splitable vs Non-splitable tenders

TASK:
Based on the inputs below, generate a bidding strategy for the MSME.

INPUTS:

MSME PROFILE:
{json.dumps(msme_profile, indent=2)}

TENDER METADATA:
{json.dumps(tender_summary, indent=2)}

TENDER CLAUSES (EXTRACTED):
{json.dumps(tender_understanding, indent=2)}

RULES:
- If tender clauses are silent, apply government MSME policy where legally applicable.
- Do NOT hallucinate tender-specific clauses.
- Clearly separate "Allowed by Policy" vs "Explicit in Tender".
- Be conservative if unsure.
- If a tender clause value is null, it means "Not mentioned in tender".
- If a tender clause is explicitly false, it means "Explicitly disallowed".
- If a tender clause is explicitly true, it means "Explicitly allowed".
- Government MSME policy applies when tender is silent (null).


OUTPUT JSON ONLY in this format:

{{
  "should_bid": true,
  "emd_strategy": {{
    "emd_payable": false,
    "reason": ""
  }},
  "pricing_strategy": {{
    "can_use_l1_plus_15": false,
    "recommended_band": "",
    "reason": ""
  }},
  "msme_advantages": [],
  "risk_level": "Low | Medium | High",
  "recommended_documents_to_highlight": [],
  "final_recommendation": ""
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    raw_text = response.text.strip()

    # Reuse same JSON cleaner logic as Step 2.4
    if raw_text.startswith("```"):
        raw_text = raw_text.split("```")[1]
    raw_text = raw_text.replace("json\n", "").strip()

    try:
        return json.loads(raw_text)
    except json.JSONDecodeError:
        raise ValueError(
            "Invalid JSON from Strategy Agent:\n" + response.text
        )
