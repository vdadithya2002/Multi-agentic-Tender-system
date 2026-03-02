from typing import Dict, Any, List


def _format_document_list(title: str, documents: List[str]) -> str:
    """
    Helper to format document lists cleanly.
    """
    if not documents:
        return f"{title}\n• No documents required."

    lines = [title]
    for doc in documents:
        lines.append(f"• {doc}")
    return "\n".join(lines)


def format_compliance_to_text(compliance: Dict[str, Any]) -> Dict[str, Any]:
    """
    Converts Compliance & Financial Agent JSON output
    into human-readable, frontend-friendly text blocks.
    """

    # --------------------------------------------------
    # Submission Type
    # --------------------------------------------------
    submission_type = compliance.get("submission_type", "Unknown")
    submission_text = f"📦 Submission Type: {submission_type}"

    # --------------------------------------------------
    # Fee Cover
    # --------------------------------------------------
    fee_cover = compliance.get("fee_cover", {})
    fee_docs = fee_cover.get("documents", [])

    if fee_cover.get("emd_required", False):
        fee_title = "A. Fee Cover (EMD Required)"
    else:
        fee_title = "A. Fee Cover (EMD Exempted)"

    fee_text = _format_document_list(fee_title, fee_docs)

    # --------------------------------------------------
    # Technical Cover
    # --------------------------------------------------
    technical_cover = compliance.get("technical_cover", {})
    tech_docs = technical_cover.get("documents", [])
    technical_text = _format_document_list(
        "B. Technical Cover Documents",
        tech_docs
    )

    # --------------------------------------------------
    # Financial Cover
    # --------------------------------------------------
    financial_cover = compliance.get("financial_cover", {})
    fin_docs = financial_cover.get("documents", [])
    financial_text = _format_document_list(
        "C. Financial Cover Documents",
        fin_docs
    )

    # --------------------------------------------------
    # Common Mistakes
    # --------------------------------------------------
    mistakes = compliance.get("common_mistakes_to_avoid", [])
    if mistakes:
        mistakes_lines = ["⚠️ Common Mistakes to Avoid:"]
        for m in mistakes:
            mistakes_lines.append(f"• {m}")
        mistakes_text = "\n".join(mistakes_lines)
    else:
        mistakes_text = "ℹ️ No common mistakes identified."

    # --------------------------------------------------
    # Final Compliance Notes
    # --------------------------------------------------
    final_notes = compliance.get(
        "final_compliance_notes",
        "No additional compliance notes."
    )

    # --------------------------------------------------
    # Return structured text blocks
    # --------------------------------------------------
    return {
        "submission_type": submission_text,
        "fee_cover": fee_text,
        "technical_cover": technical_text,
        "financial_cover": financial_text,
        "common_mistakes": mistakes_text,
        "final_notes": final_notes
    }
