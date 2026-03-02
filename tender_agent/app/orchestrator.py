from typing import Dict, Any, List

# Step 2.1
from app.agents.msme_profile_logic import normalize_msme_profile

# Step 2.2
from app.agents.tender_discovery_logic import discover_tenders

# Step 2.4
from app.agents.tender_understanding_logic import understand_tender

# Step 2.5
from app.agents.strategy_advantage_logic import generate_bidding_strategy

# Step 2.6
from app.agents.compliance_financial_logic import generate_compliance_pack

# Step 2.7
from app.agents.submission_architecture_logic import build_submission_architecture


def run_tender_pipeline(
    raw_msme_profile: Dict[str, Any],
    tender_catalog: List[Dict[str, Any]],
    reserved_items: List[str],
    user_documents: Dict[str, str],
    output_dir: str = "output/submission_package"
) -> Dict[str, Any]:
    """
    Master orchestrator for India Tender Brain.
    Coordinates all agents from MSME profiling to submission ZIP.
    """

    # --------------------------------------------------
    # STEP 2.1 — Normalize MSME Profile
    # --------------------------------------------------
    msme_profile = normalize_msme_profile(raw_msme_profile)

    # --------------------------------------------------
    # STEP 2.2 — Tender Discovery
    # --------------------------------------------------
    discovered_tenders = discover_tenders(
        msme_profile=msme_profile,
        tender_catalog=tender_catalog,
        reserved_items=reserved_items
    )

    if not discovered_tenders:
        return {
            "status": "NO_TENDERS_FOUND",
            "message": "No relevant tenders found for this MSME profile."
        }

    # Select highest priority tender
    selected_tender = sorted(
        discovered_tenders,
        key=lambda x: x["priority_score"],
        reverse=True
    )[0]

    # --------------------------------------------------
    # STEP 2.4 — Tender Understanding
    # --------------------------------------------------
    # Combine all tender PDFs (details + bid doc + BOQ)
    tender_pdfs = selected_tender.get("pdfs", {})
    tender_understanding_results = []

    for pdf_type, pdf_path in tender_pdfs.items():
        try:
            understanding = understand_tender(pdf_path)
            tender_understanding_results.append(understanding)
        except Exception as e:
            tender_understanding_results.append({
                "pdf": pdf_path,
                "error": str(e)
            })

    # Merge understanding results conservatively
    # (first non-null wins)
    merged_understanding = {}
    for result in tender_understanding_results:
        for key, value in result.items():
            if key not in merged_understanding or merged_understanding[key] is None:
                merged_understanding[key] = value

    # --------------------------------------------------
    # STEP 2.5 — Strategy & Advantage
    # --------------------------------------------------
    strategy_output = generate_bidding_strategy(
        msme_profile=msme_profile,
        tender_summary={
            "tender_id": selected_tender["tender_id"],
            "category": selected_tender.get("category"),
            "department": selected_tender.get("department")
        },
        tender_understanding=merged_understanding
    )

    # --------------------------------------------------
    # STEP 2.6 — Compliance & Financial Planning
    # --------------------------------------------------
    compliance_pack = generate_compliance_pack(
        msme_profile=msme_profile,
        tender_understanding=merged_understanding,
        strategy_output=strategy_output
    )

    # --------------------------------------------------
    # STEP 2.7 — Submission Architecture & ZIP
    # --------------------------------------------------
    submission_package = build_submission_architecture(
        compliance_pack=compliance_pack,
        msme_documents=user_documents,
        output_dir=output_dir
    )

    # --------------------------------------------------
    # FINAL RESPONSE (For Frontend / API)
    # --------------------------------------------------
    return {
        "status": "SUCCESS",
        "msme_profile": msme_profile,
        "selected_tender": selected_tender,
        "tender_understanding": merged_understanding,
        "strategy": strategy_output,
        "compliance": compliance_pack,
        "submission_package": submission_package
    }
