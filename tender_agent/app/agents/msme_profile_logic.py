def normalize_msme_profile(raw_profile: dict) -> dict:
    """
    Normalize MSME profile input and derive supplier classification.
    Deterministic, rule-based logic only.
    """

    # Defaults
    udyam_registered = raw_profile.get("udyam_registered", False)
    sector = raw_profile.get("sector", "").strip()
    products = raw_profile.get("products", [])
    turnover = raw_profile.get("turnover", "")
    woman_owned = raw_profile.get("woman_owned", False)
    scst_owned = raw_profile.get("scst_owned", False)
    local_content_percent = raw_profile.get("local_content_percent", 0)
    documents = raw_profile.get("documents", {})

    # Derive Local Supplier Class
    if local_content_percent >= 50:
        local_supplier_class = "Class I"
    elif local_content_percent >= 20:
        local_supplier_class = "Class II"
    else:
        local_supplier_class = "Non-Local"

    return {
        "udyam_registered": udyam_registered,
        "sector": sector,
        "products": products,
        "turnover": turnover,
        "woman_owned": woman_owned,
        "scst_owned": scst_owned,
        "local_content_percent": local_content_percent,
        "local_supplier_class": local_supplier_class,
        "documents": documents
    }
