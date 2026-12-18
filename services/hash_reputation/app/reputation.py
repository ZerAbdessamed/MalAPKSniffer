# Add verified SHA-256 indicators here or connect an external reputation provider.
# Empty by default: no sample is considered malicious without an actual known indicator.
KNOWN_HASHES = {}

def lookup_hash(sha256: str) -> dict:
    entry = KNOWN_HASHES.get(sha256.lower())
    return {"known": entry is not None, "label": entry or None, "source": "local-demo-database"}
