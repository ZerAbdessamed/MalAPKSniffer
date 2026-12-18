from services.fusion_engine.app.fusion import fuse

def test_empty_sample_is_not_malicious_by_default():
    result = fuse("a"*64, {"known": False}, {"permissions": [], "suspicious_permissions": [], "suspicious_strings": []},
                  {"prediction": "BENIGN", "confidence": 0.8, "training_data": "synthetic-demo-only"})
    assert result["verdict"] == "BENIGN"
    assert result["risk_score"] == 0
