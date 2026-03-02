import json
import os
import zipfile
from app.utils.gemini_client import get_gemini_client


def extract_json_block(text: str) -> str:
    """
    Safely extract the first JSON object from LLM output.
    Handles markdown fences and extra text.
    """
    text = text.strip()

    # Remove markdown fences
    if text.startswith("```"):
        text = text.split("```")[1]

    text = text.replace("json\n", "").strip()

    start = text.find("{")
    end = text.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("No JSON object found in Gemini output")

    return text[start:end + 1]


def build_submission_architecture(
    compliance_pack: dict,
    msme_documents: dict,
    output_dir: str = "output/submission_package"
) -> dict:
    """
    Generates folder architecture and creates an upload-ready ZIP
    for tender submission.
    """

    client = get_gemini_client()

    prompt = f"""
You are a government e-procurement compliance expert.

TASK:
Create a submission folder architecture using the inputs.

INPUTS:

COMPLIANCE PACK:
{json.dumps(compliance_pack, indent=2)}

MSME DOCUMENT INVENTORY:
{json.dumps(msme_documents, indent=2)}

RULES:
- Fee, Technical, and Financial documents must be strictly separated
- Do not place BOQ or price files in Technical
- Use simple, portal-friendly folder names
- If a required document is missing, flag it

OUTPUT JSON ONLY in this format:

{{
  "folders": {{
    "A_Fee": [
      {{
        "display_name": "",
        "file_path": ""
      }}
    ],
    "B_Technical": [],
    "C_Financial": []
  }},
  "missing_documents": [],
  "notes": ""
}}


IMPORTANT:
- file_path MUST be taken exactly from MSME DOCUMENT INVENTORY values
- display_name can be a user-friendly name

"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    raw_text = response.text
    clean_json = extract_json_block(raw_text)

    try:
        architecture = json.loads(clean_json)
    except json.JSONDecodeError:
        raise ValueError(
            "Invalid JSON from Submission Architecture Agent:\n"
            + raw_text
        )

    # --------------------------------------------------
    # Create folders (optional but good for clarity)
    # --------------------------------------------------
    os.makedirs(output_dir, exist_ok=True)
    for folder in architecture["folders"]:
        os.makedirs(os.path.join(output_dir, folder), exist_ok=True)

    # --------------------------------------------------
    # Create ZIP (THIS IS THE REAL DELIVERABLE)
    # --------------------------------------------------
    zip_path = f"{output_dir}.zip"

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for folder, files in architecture["folders"].items():
            for file_obj in files:
                file_path = file_obj["file_path"]
                if os.path.exists(file_path):
                    zipf.write(
                        file_path,
                        arcname=os.path.join(folder, os.path.basename(file_path))
                    )

    architecture["zip_path"] = zip_path
    return architecture
