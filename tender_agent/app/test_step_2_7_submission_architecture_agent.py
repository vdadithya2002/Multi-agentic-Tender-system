from app.agents.submission_architecture_logic import build_submission_architecture

def test_submission_architecture():
    compliance_pack = {
        "submission_type": "Three-Cover",
        "fee_cover": {
            "documents": ["EMD Payment Receipt"]
        },
        "technical_cover": {
            "documents": [
                "Udyam Registration Certificate",
                "ISO Certification",
                "Experience Certificates"
            ]
        },
        "financial_cover": {
            "documents": ["BOQ (Price Bid Only)"]
        }
    }

    msme_documents = {
        "EMD Payment Receipt": "local_storage/users/demo_user/emd_receipt.pdf",
        "Udyam Registration Certificate": "local_storage/users/demo_user/udyam.pdf",
        "ISO Certification": "local_storage/users/demo_user/iso.pdf",
        "Experience Certificates": "local_storage/users/demo_user/experience.pdf",
        "BOQ (Price Bid Only)": "local_storage/users/demo_user/boq.pdf"
    }

    result = build_submission_architecture(
        compliance_pack,
        msme_documents
    )

    print("\n--- SUBMISSION ARCHITECTURE OUTPUT ---")
    print(result)

    assert "folders" in result
    assert "zip_path" in result

if __name__ == "__main__":
    test_submission_architecture()
