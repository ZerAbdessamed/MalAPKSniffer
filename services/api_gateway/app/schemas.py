from pydantic import BaseModel
from typing import Any

class ScanAccepted(BaseModel):
    scan_id: str
    status: str
    sha256: str

class ScanResult(BaseModel):
    scan_id: str
    filename: str
    sha256: str
    status: str
    verdict: str | None = None
    risk_score: int | None = None
    result: dict[str, Any] | None = None
