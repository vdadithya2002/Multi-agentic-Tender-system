import json
import os
from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any

router = APIRouter(prefix="/tenders", tags=["Tenders"])

TENDER_CATALOG_PATH = "app/data/tender_catalog.json"


def load_tender_catalog() -> List[Dict[str, Any]]:
    if not os.path.exists(TENDER_CATALOG_PATH):
        raise FileNotFoundError("Tender catalog file not found")

    with open(TENDER_CATALOG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


@router.get("/", response_model=List[Dict[str, Any]])
def list_tenders():
    """
    Returns all available tenders from the tender catalog.
    Used to display tenders in frontend.
    """

    try:
        tenders = load_tender_catalog()
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to load tender catalog: {str(e)}"
        )

    tender_cards = []
    for tender in tenders:
        tender_cards.append({
            "tender_id": tender.get("tender_id"),
            "title": tender.get("title"),
            "department": tender.get("department"),
            "category": tender.get("category"),
            "description": tender.get("description"),
        })

    # ✅ THIS IS THE FIX
    return tender_cards
