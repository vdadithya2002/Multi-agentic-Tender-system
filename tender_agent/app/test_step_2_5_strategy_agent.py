from app.agents.strategy_advantage_logic import generate_bidding_strategy

def test_strategy_agent():
    msme_profile = {
        "udyam_registered": True,
        "sector": "Civil Works",
        "products": ["Road Construction", "RMC"],
        "woman_owned": False,
        "scst_owned": False,
        "local_supplier_class": "Class I"
    }

    tender_summary = {
        "tender_id": "2025_NHAI_256994_2",
        "category": "Civil Works – Highways"
    }

    tender_understanding = {
        "emd_amount": None,
        "emd_exempt_for_msme": False,
        "purchase_preference": False,
        "is_splitable": False,
        "submission_type": ""
    }

    result = generate_bidding_strategy(
        msme_profile,
        tender_summary,
        tender_understanding
    )

    print("\n--- STRATEGY OUTPUT ---")
    print(result)

    assert "should_bid" in result
    assert "pricing_strategy" in result
    assert "risk_level" in result

if __name__ == "__main__":
    test_strategy_agent()
