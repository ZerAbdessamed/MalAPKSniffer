import hashlib, json, uuid
from datetime import datetime, timezone
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .config import UPLOAD_DIR, MAX_UPLOAD_MB
from .db import SessionLocal, Scan
from .schemas import ScanAccepted, ScanResult
from services.scan_orchestrator.app.pipeline import analyze_sample

app = FastAPI(title="MalAPKSniffer API", version="0.1.0", description="Lightweight Android APK analysis platform")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

def process_scan(scan_id: str, file_path: str, sha256: str):
    db: Session = SessionLocal()
    try:
        record = db.get(Scan, scan_id)
        if not record:
            return
        record.status = "processing"
        db.commit()
        result = analyze_sample(Path(file_path), sha256)
        record.status = "completed"
        record.verdict = result["verdict"]
        record.risk_score = result["risk_score"]
        record.result_json = json.dumps(result)
        db.commit()
    except Exception as exc:
        record = db.get(Scan, scan_id)
        if record:
            record.status = "failed"
            record.result_json = json.dumps({"error": str(exc)})
            db.commit()
    finally:
        db.close()

@app.get("/health")
def health():
    return {"status": "ok", "service": "api-gateway"}

@app.post("/api/scans", response_model=ScanAccepted, status_code=202)
async def submit_scan(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    filename = Path(file.filename or "upload.apk").name
    if not filename.lower().endswith(".apk"):
        raise HTTPException(400, "Only .apk files are accepted")
    content = await file.read()
    if not content:
        raise HTTPException(400, "Uploaded file is empty")
    if len(content) > MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(413, f"File exceeds {MAX_UPLOAD_MB} MB limit")
    sha256 = hashlib.sha256(content).hexdigest()
    scan_id = str(uuid.uuid4())
    stored_path = UPLOAD_DIR / f"{sha256}.apk"
    stored_path.write_bytes(content)
    db = SessionLocal()
    try:
        row = Scan(id=scan_id, filename=filename, sha256=sha256, status="queued",
                   created_at=datetime.now(timezone.utc).isoformat())
        db.add(row); db.commit()
    finally:
        db.close()
    background_tasks.add_task(process_scan, scan_id, str(stored_path), sha256)
    return ScanAccepted(scan_id=scan_id, status="queued", sha256=sha256)

@app.get("/api/scans", response_model=list[ScanResult])
def list_scans():
    db = SessionLocal()
    try:
        rows = db.query(Scan).order_by(Scan.created_at.desc()).limit(100).all()
        return [ScanResult(scan_id=r.id, filename=r.filename, sha256=r.sha256, status=r.status,
                           verdict=r.verdict, risk_score=r.risk_score,
                           result=json.loads(r.result_json) if r.result_json else None) for r in rows]
    finally:
        db.close()

@app.get("/api/scans/{scan_id}", response_model=ScanResult)
def get_scan(scan_id: str):
    db = SessionLocal()
    try:
        r = db.get(Scan, scan_id)
        if not r:
            raise HTTPException(404, "Scan not found")
        return ScanResult(scan_id=r.id, filename=r.filename, sha256=r.sha256, status=r.status,
                          verdict=r.verdict, risk_score=r.risk_score,
                          result=json.loads(r.result_json) if r.result_json else None)
    finally:
        db.close()
