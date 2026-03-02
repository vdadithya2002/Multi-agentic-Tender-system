from app.agents.compliance_financial_logic import generate_compliance_pack


def test_compliance_agent():
    msme_profile = {
        "udyam_registered": True,
        "documents": {
            "udyam_cert": "udyam.pdf",
            "iso_cert": "iso.pdf",
            "experience_cert": "exp.pdf"
        }
    }

    tender_understanding = {
        "emd_amount": 50000,
        "submission_type": "Three-Cover"
    }

    strategy_output = {
        "emd_strategy": { "emd_payable": True },
        "recommended_documents_to_highlight": [
            "Udyam Registration Certificate",
            "Experience certificates"
        ]
    }

    result = generate_compliance_pack(
        msme_profile,
        tender_understanding,
        strategy_output
    )

    print("\n--- COMPLIANCE PACK OUTPUT ---")
    print(result)

    assert "fee_cover" in result
    assert "technical_cover" in result
    assert "financial_cover" in result


if __name__ == "__main__":
    test_compliance_agent()
