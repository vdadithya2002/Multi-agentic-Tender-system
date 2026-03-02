import json
from app.utils.gemini_client import get_gemini_client


def generate_compliance_pack(
    msme_profile: dict,
    tender_understanding: dict,
    strategy_output: dict
) -> dict:
    """
    Generates submission-ready compliance and financial instructions
    for government tenders.
    """

    client = get_gemini_client()

    prompt = f"""
You are a government tender compliance officer.

TASK:
Prepare submission instructions for the bidder based on the inputs.

INPUTS:

MSME PROFILE:
{json.dumps(msme_profile, indent=2)}

TENDER UNDERSTANDING:
{json.dumps(tender_understanding, indent=2)}

BIDDING STRATEGY:
{json.dumps(strategy_output, indent=2)}

RULES:
- Follow tender submission structure strictly
- Do NOT mix financial info into technical cover
- If EMD is payable → require payment proof
- If EMD is exempt → require Bid Security Declaration
- List documents per cover clearly
- Be conservative if unclear

OUTPUT JSON ONLY in this format:

{{
  "submission_type": "Three-Cover",
  "fee_cover": {{
    "emd_required": true,
    "documents": []
  }},
  "technical_cover": {{
    "documents": []
  }},
  "financial_cover": {{
    "documents": []
  }},
  "common_mistakes_to_avoid": [],
  "final_compliance_notes": ""
}}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    raw_text = response.text.strip()

    if raw_text.startswith("```"):
        raw_text = raw_text.split("```")[1]
    raw_text = raw_text.replace("json\n", "").strip()

    try:
        return json.loads(raw_text)
    except json.JSONDecodeError:
        raise ValueError(
            "Invalid JSON from Compliance Agent:\n" + response.text
        )
