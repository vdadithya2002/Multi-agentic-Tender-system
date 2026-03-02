from typing import Dict, Any


def format_strategy_to_text(strategy: Dict[str, Any]) -> Dict[str, Any]:
    """
    Converts Strategy & Advantage Agent JSON output
    into frontend-friendly, human-readable explanations.
    """

    # --------------------------------------------------
    # Should Bid
    # --------------------------------------------------
    should_bid = strategy.get("should_bid", False)
    should_bid_text = (
        "✅ You SHOULD bid for this tender."
        if should_bid
        else "❌ You should NOT bid for this tender."
    )

    # --------------------------------------------------
    # Risk Level
    # --------------------------------------------------
    risk_level = strategy.get("risk_level", "Unknown")
    risk_text = f"⚠️ Risk Level: {risk_level}"

    # --------------------------------------------------
    # EMD Explanation
    # --------------------------------------------------
    emd_strategy = strategy.get("emd_strategy", {})
    emd_payable = emd_strategy.get("emd_payable", False)

    if emd_payable:
        emd_text = (
            "❌ Earnest Money Deposit (EMD) exemption is NOT allowed.\n"
            + emd_strategy.get("reason", "")
        )
    else:
        emd_text = (
            "✅ You are eligible for EMD exemption.\n"
            + emd_strategy.get("reason", "")
        )

    # --------------------------------------------------
    # Pricing Strategy
    # --------------------------------------------------
    pricing_strategy = strategy.get("pricing_strategy", {})
    can_use_l1_plus_15 = pricing_strategy.get("can_use_l1_plus_15", False)

    if can_use_l1_plus_15:
        pricing_text = (
            "💡 You can use MSME purchase preference (L1 + 15%).\n"
            + pricing_strategy.get("reason", "")
        )
    else:
        pricing_text = (
            "💰 You must bid as the LOWEST bidder (L1).\n"
            + pricing_strategy.get("reason", "")
        )

    # --------------------------------------------------
    # MSME Advantages
    # --------------------------------------------------
    advantages = strategy.get("msme_advantages", [])
    if advantages:
        advantages_text = ["🎯 MSME Advantages:"]
        for adv in advantages:
            advantages_text.append(f"• {adv}")
        advantages_text = "\n".join(advantages_text)
    else:
        advantages_text = "ℹ️ No special MSME advantages apply for this tender."

    # --------------------------------------------------
    # Final Recommendation
    # --------------------------------------------------
    final_recommendation = strategy.get(
        "final_recommendation",
        "No final recommendation provided."
    )

    # --------------------------------------------------
    # Return structured text blocks
    # --------------------------------------------------
    return {
        "decision": should_bid_text,
        "risk": risk_text,
        "emd": emd_text,
        "pricing": pricing_text,
        "advantages": advantages_text,
        "recommendation": final_recommendation
    }
# Backwards-compatible alias expected by routes
format_strategy_text = format_strategy_to_text