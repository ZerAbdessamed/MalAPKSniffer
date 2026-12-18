def fuse(sha256: str, reputation: dict, static: dict, ml: dict) -> dict:
    reasons = []
    score = 0
    if reputation.get("known"):
        score += 70
        reasons.append(f"Hash found in local reputation list: {reputation.get('label')}")
    suspicious_permissions = static.get("suspicious_permissions", [])
    suspicious_strings = static.get("suspicious_strings", [])
    score += min(30, len(suspicious_permissions) * 7)
    score += min(20, len(suspicious_strings) * 5)
    if suspicious_permissions:
        reasons.append("Sensitive Android permissions detected: " + ", ".join(suspicious_permissions))
    if suspicious_strings:
        reasons.append("Suspicious code-related indicators found: " + ", ".join(suspicious_strings))
    # ML is supporting evidence only because the included model is trained on synthetic data.
    if ml.get("training_data") != "synthetic-demo-only":
        if ml.get("prediction") == "MALICIOUS": score += 15
        elif ml.get("prediction") == "SUSPICIOUS": score += 7
    score = min(100, score)
    if reputation.get("known") or score >= 65: verdict = "MALICIOUS"
    elif score >= 25 or ml.get("prediction") in ("SUSPICIOUS", "MALICIOUS"): verdict = "SUSPICIOUS"
    else: verdict = "BENIGN"
    if not reasons:
        reasons.append("No configured static indicators or local reputation hit were identified.")
    return {"sha256": sha256, "verdict": verdict, "risk_score": score,
            "confidence": ml.get("confidence"), "ml": ml, "reputation": reputation,
            "static_analysis": static, "evidence": reasons,
            "recommended_action": "QUARANTINE_AND_REVIEW" if verdict == "MALICIOUS" else
                                 "ANALYST_REVIEW" if verdict == "SUSPICIOUS" else "NO_ACTION",
            "disclaimer": "Heuristic and synthetic-demo ML output; not a definitive malware determination."}
