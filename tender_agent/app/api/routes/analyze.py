import json
import os
from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from app.api.formatters.strategy_text import format_strategy_text
from pydantic import BaseModel



# MSME profile store (shared)
from app.api.routes.msme import MSME_PROFILE_STORE

# Tender catalog loader
from app.api.routes.tenders import load_tender_catalog

# Orchestrator components (partial pipeline)
from app.agents.msme_profile_logic import normalize_msme_profile
from app.agents.tender_discovery_logic import discover_tenders
from app.agents.tender_understanding_logic import understand_tender
from app.agents.strategy_advantage_logic import generate_bidding_strategy

# --------------------------------------------------
# Router
# --------------------------------------------------
router = APIRouter(prefix="/tenders", tags=["Tender Analysis"])

class AnalyzeRequest(BaseModel):
    msme_profile: Dict[str, Any]
    
# --------------------------------------------------
# Helper: Convert strategy JSON to human text
# --------------------------------------------------
def format_strategy_text(strategy: Dict[str, Any]) -> Dict[str, Any]:
    """
    Converts strategy JSON into frontend-friendly explanation.
    """

    return {
        "should_bid": "Yes" if strategy.get("should_bid") else "No",
        "risk_level": strategy.get("risk_level"),
        "emd_message": strategy["emd_strategy"]["reason"],
        "pricing_message": strategy["pricing_strategy"]["reason"],
        "key_advantages": strategy.get("msme_advantages", []),
        "final_recommendation": strategy.get("final_recommendation")
    }


# --------------------------------------------------
# Analyze Tender (Strategy Only)
# --------------------------------------------------
@router.post("/{tender_id}/analyze")
def analyze_tender(tender_id: str, payload: AnalyzeRequest):
    """
    Analyzes a tender up to Strategy & Advantage stage.
    Does NOT generate submission ZIP.
    """

    # 1️⃣ Ensure MSME profile exists
    if "active" not in MSME_PROFILE_STORE:
        raise HTTPException(
            status_code=400,
            detail="MSME profile not found. Please create MSME profile first."
        )

    raw_msme_profile = payload.msme_profile or MSME_PROFILE_STORE["active"]

    if not raw_msme_profile:
        raise HTTPException(
            status_code=400,
            detail="MSME profile is empty. Please create MSME profile first."
        )
    msme_profile = normalize_msme_profile(raw_msme_profile)

    # 2️⃣ Load tender catalog
    tenders = load_tender_catalog()

    tender = next((t for t in tenders if t["tender_id"] == tender_id), None)

    if not tender:
        raise HTTPException(
            status_code=404,
            detail=f"Tender with ID {tender_id} not found."
        )

    # 3️⃣ Understand tender (PDF reading)
    tender_understanding_results = []
    for _, pdf_path in tender.get("pdfs", {}).items():
        try:
            tender_understanding_results.append(
                understand_tender(pdf_path)
            )
        except Exception:
            continue

    if not tender_understanding_results:
        raise HTTPException(
            status_code=500,
            detail="Failed to read tender documents."
        )

    # Merge understanding conservatively
    tender_understanding = {}
    for result in tender_understanding_results:
        for key, value in result.items():
            if key not in tender_understanding or tender_understanding[key] is None:
                tender_understanding[key] = value

    # 4️⃣ Generate strategy
    strategy = generate_bidding_strategy(
        msme_profile=msme_profile,
        tender_summary={
            "tender_id": tender["tender_id"],
            "category": tender.get("category"),
            "department": tender.get("department")
        },
        tender_understanding=tender_understanding
    )

    # 5️⃣ Convert to human-readable output
    return {
        "tender_id": tender_id,
        "tender_title": tender.get("title"),
        "analysis": format_strategy_text(strategy)
    }
