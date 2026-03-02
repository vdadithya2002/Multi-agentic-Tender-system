from app.agents.msme_profile_logic import normalize_msme_profile

def test_msme_profile_logic():
    raw_input = {
        "udyam_registered": True,
        "sector": "Leather Goods",
        "products": ["Leather Bags"],
        "turnover": "Micro",
        "woman_owned": True,
        "scst_owned": False,
        "local_content_percent": 65,
        "documents": {
            "udyam_certificate": "gs://tendersagent/users/demo/udyam.pdf",
            "iso_certificate": "gs://tendersagent/users/demo/iso.pdf"
        }
    }

    result = normalize_msme_profile(raw_input)

    print("\n--- MSME PROFILE NORMALIZED ---")
    print(result)

    assert result["udyam_registered"] is True
    assert result["local_supplier_class"] == "Class I"
    assert result["woman_owned"] is True
    assert "documents" in result

if __name__ == "__main__":
    test_msme_profile_logic()
