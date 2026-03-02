def discover_tenders(msme_profile, tender_catalog, reserved_items):
    results = []

    for tender in tender_catalog:
        score = 50
        badges = []

        # Product / sector match
        if (
            tender["category"] in msme_profile["products"]
            or tender["category"] == msme_profile["sector"]
        ):
            score += 20
            badges.append("PROFILE_MATCH")

        
        category_lower = tender["category"].lower()

        is_reserved = any(
            reserved_item.lower() in category_lower
            or category_lower in reserved_item.lower()
            for reserved_item in reserved_items
)

        if is_reserved:
            score += 40
            badges.append("EXCLUSIVE_MSME")
        # Demographic advantage
        if msme_profile.get("woman_owned") or msme_profile.get("scst_owned"):
            score += 10

        results.append({
            "tender_id": tender["tender_id"],
            "title": tender["title"],
            "department": tender["department"],
            "category": tender["category"],
            "badges": badges,
            "priority_score": score,
            "pdfs": tender["pdfs"]
        })

    return sorted(results, key=lambda x: x["priority_score"], reverse=True)
