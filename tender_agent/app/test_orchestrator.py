from app.orchestrator import run_tender_pipeline
import json

# Load catalog and reserved items from JSON files
with open("app/data/tender_catalog.json") as f:
    TENDER_CATALOG = json.load(f)

with open("app/data/reserved_items.json") as f:
    RESERVED_ITEMS = json.load(f)["reserved_items"]


def test_orchestrator():
    raw_msme_profile = {
        "udyam_registered": True,
        "sector": "Civil Works",
        "products": ["Road Construction", "RMC"],
        "local_content_percent": 65,
        "woman_owned": False,
        "scst_owned": False,
        "documents": {}
    }

    user_documents = {
        "local_storage/users/demo_user/emd_receipt.pdf": "local_storage/users/demo_user/emd_receipt.pdf",
        "local_storage/users/demo_user/udyam.pdf": "local_storage/users/demo_user/udyam.pdf",
        "local_storage/users/demo_user/iso.pdf": "local_storage/users/demo_user/iso.pdf",
        "local_storage/users/demo_user/experience.pdf": "local_storage/users/demo_user/experience.pdf",
        "local_storage/users/demo_user/boq.pdf": "local_storage/users/demo_user/boq.pdf"
    }

    result = run_tender_pipeline(
        raw_msme_profile=raw_msme_profile,
        tender_catalog=TENDER_CATALOG,
        reserved_items=RESERVED_ITEMS,
        user_documents=user_documents
    )

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    test_orchestrator()
