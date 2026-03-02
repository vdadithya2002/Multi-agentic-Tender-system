import json
from app.agents.tender_discovery_logic import discover_tenders

def test_tender_discovery():
    # Load catalog
    with open("app/data/tender_catalog.json") as f:
        tender_catalog = json.load(f)

    # Load reserved items
    with open("app/data/reserved_items.json") as f:
        reserved_items = json.load(f)["reserved_items"]

    # MSME context (from Step 2.1)
    msme_profile = {
        "sector": "Leather Goods",
        "products": ["Leather Bags"],
        "woman_owned": True,
        "scst_owned": False
    }

    results = discover_tenders(
        msme_profile=msme_profile,
        tender_catalog=tender_catalog,
        reserved_items=reserved_items
    )

    print("\n--- TENDER DISCOVERY OUTPUT ---")
    for r in results:
        print(
            r["tender_id"],
            r["title"],
            r["priority_score"],
            r["badges"]
        )

    # Critical assertions

    assert "EXCLUSIVE_MSME" in results[0]["badges"]

if __name__ == "__main__":
    test_tender_discovery()
