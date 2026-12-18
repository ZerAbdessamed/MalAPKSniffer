from pathlib import Path
import joblib

MODEL_PATH = Path(__file__).parent / "model.joblib"
_model = None

def _load_or_train():
    global _model
    if _model is not None:
        return _model
    if MODEL_PATH.exists():
        _model = joblib.load(MODEL_PATH)
        return _model
    # Synthetic data is only a wiring/demo aid, not a research-grade malware dataset.
    from sklearn.ensemble import RandomForestClassifier
    X = [[0,0,0,0,0],[2,1,0,1,0],[8,4,3,1,0],[1,0,0,0,0],
         [10,6,5,1,1],[4,2,1,1,0],[0,0,0,0,1],[6,3,2,1,0]]
    y = ["BENIGN","SUSPICIOUS","MALICIOUS","BENIGN",
         "MALICIOUS","SUSPICIOUS","MALICIOUS","SUSPICIOUS"]
    _model = RandomForestClassifier(n_estimators=80, random_state=42, class_weight="balanced")
    _model.fit(X, y)
    return _model

def predict(features: dict) -> dict:
    model = _load_or_train()
    keys = ["permission_count","suspicious_permission_count","suspicious_string_count","has_network_permission","reputation_hit"]
    vector = [[features.get(k, 0) for k in keys]]
    probabilities = model.predict_proba(vector)[0]
    classes = list(model.classes_)
    idx = int(probabilities.argmax())
    return {"prediction": str(classes[idx]), "confidence": round(float(probabilities[idx]), 4),
            "model_version": "demo-synthetic-0.1", "training_data": "synthetic-demo-only",
            "probabilities": {str(c): round(float(p), 4) for c,p in zip(classes, probabilities)}}
