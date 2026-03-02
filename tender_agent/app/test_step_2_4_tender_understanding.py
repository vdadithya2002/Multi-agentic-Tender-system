from app.agents.tender_understanding_logic import understand_tender

def test_tender_understanding():
    pdf_path = "local_storage/tenders/tender1/tender1_details.pdf"

    result = understand_tender(pdf_path)

    print("\n--- TENDER UNDERSTANDING OUTPUT ---")
    print(result)

    assert "emd_exempt_for_msme" in result
    assert "purchase_preference" in result
    assert "submission_type" in result
    assert isinstance(result["raw_clauses_found"], list)

if __name__ == "__main__":
    test_tender_understanding()
