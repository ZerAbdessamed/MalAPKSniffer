from pathlib import Path
from services.static_analyzer.app.analyzer import analyze_apk
from services.inference_service.app.inference import predict
from services.fusion_engine.app.fusion import fuse
from services.hash_reputation.app.reputation import lookup_hash

def analyze_sample(path: Path, sha256: str) -> dict:
    reputation = lookup_hash(sha256)
    static = analyze_apk(path)
    features = {
        "permission_count": len(static.get("permissions", [])),
        "suspicious_permission_count": len(static.get("suspicious_permissions", [])),
        "suspicious_string_count": len(static.get("suspicious_strings", [])),
        "has_network_permission": int("android.permission.INTERNET" in static.get("permissions", [])),
        "reputation_hit": int(reputation["known"]),
    }
    ml = predict(features)
    return fuse(sha256, reputation, static, ml)
