import json
from fastapi import APIRouter, HTTPException
from typing import Dict, Any

from app.agents.msme_profile_logic import normalize_msme_profile
from app.agents.tender_understanding_logic import understand_tender
from app.agents.strategy_advantage_logic import generate_bidding_strategy as derive_strategy
from app.agents.compliance_financial_logic import generate_compliance_pack as derive_compliance
from app.agents.submission_architecture_logic import build_submission_architecture

from app.api.formatters.strategy_text import format_strategy_to_text
from app.api.formatters.compliance_text import format_compliance_to_text


router = APIRouter(prefix="/submission", tags=["Submission"])


# --------------------------------------------------
# Load Tender Catalog
# --------------------------------------------------
TENDER_CATALOG_PATH = "app/data/tender_catalog.json"


def load_tender_catalog():
    with open(TENDER_CATALOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


# --------------------------------------------------
# SUBMIT / GO FOR TENDER
# --------------------------------------------------
@router.post("/", include_in_schema=True)
def submit_for_tender(payload: Dict[str, Any]):
    """
    Full agentic pipeline for 'Go for this tender'
    """

    # ------------------------------
    # 1. Validate Input
    # ------------------------------
    raw_profile = payload.get("msme_profile")
    tender_id = payload.get("tender_id")

    if not raw_profile or not tender_id:
        raise HTTPException(
            status_code=400,
            detail="msme_profile and tender_id are required"
        )

    # ------------------------------
    # 2. Normalize MSME Profile
    # ------------------------------
    msme_profile = normalize_msme_profile(raw_profile)

    # ------------------------------
    # 3. Load Tender
    # ------------------------------
    tenders = load_tender_catalog()
    tender = next(
        (t for t in tenders if t["tender_id"] == tender_id),
        None
    )

    if not tender:
        raise HTTPException(
            status_code=404,
            detail="Tender not found"
        )

    # ------------------------------
    # 4. Tender Understanding Agent
    # ------------------------------
    tender_understanding = understand_tender(
        tender["pdfs"]["details"]
    )

    # ------------------------------
    # 5. Strategy & Advantage Agent
    # ------------------------------
    strategy = derive_strategy(
        msme_profile=msme_profile,
        tender=tender,
        tender_understanding=tender_understanding
    )

    # ------------------------------
    # 6. Compliance & Financial Agent
    # ------------------------------
    compliance = derive_compliance(
        msme_profile=msme_profile,
        tender=tender,
        tender_understanding=tender_understanding,
        strategy=strategy
    )

    # ------------------------------
    # 7. Submission Architecture Agent
    # ------------------------------
    submission_package = build_submission_architecture(
        compliance_pack=compliance,
        msme_documents=msme_profile.get("documents", {})
    )

    # ------------------------------
    # 8. Format for Frontend
    # ------------------------------
    strategy_text = format_strategy_to_text(strategy)
    compliance_text = format_compliance_to_text(compliance)

    # ------------------------------
    # 9. Final Response
    # ------------------------------
    return {
        "status": "READY_FOR_SUBMISSION",
        "tender": {
            "tender_id": tender["tender_id"],
            "title": tender["title"],
            "department": tender["department"],
            "category": tender["category"]
        },
        "strategy": strategy_text,
        "compliance": compliance_text,
        "submission_package": {
            "zip_path": submission_package["zip_path"],
            "missing_documents": submission_package.get("missing_documents", []),
            "notes": submission_package.get("notes", "")
        }
    }
