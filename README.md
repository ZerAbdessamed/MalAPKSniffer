# MalAPKSniffer

Lightweight, modular Android APK analysis platform. It preserves the original microservices-oriented monorepo layout while keeping local development simple.

## Features
- FastAPI API gateway with asynchronous scan submission and status retrieval.
- APK SHA-256 hashing and safe file validation.
- Static APK metadata and permission extraction using Androguard when installed.
- Explainable heuristic findings (not a substitute for a trained malware detector).
- Replaceable scikit-learn inference service with a clearly labeled synthetic-data demo model.
- Transparent risk fusion (0–100) with evidence and recommendations.
- SQLite persistence and local artifact storage for the default profile.
- Next.js dashboard starter and Kotlin Android client starter.
- Optional infrastructure directories for future PostgreSQL, Redis, RabbitMQ, MinIO and Traefik integration.

## Architecture

```mermaid
flowchart LR
  A[Android Client / Web Dashboard] --> G[API Gateway]
  G --> O[Scan Orchestrator]
  O --> H[Hash Reputation]
  O --> S[Static Analyzer]
  O --> I[Inference Service]
  O --> F[Fusion Engine]
  F --> D[(SQLite)]
  F --> N[Notification Service]
  G --> D
```

The default implementation uses a lightweight in-process orchestrator and SQLite so it can run without a distributed infrastructure stack. Service boundaries are kept in separate modules and can later be moved behind RabbitMQ/HTTP contracts.

## Requirements
- Python 3.11+
- Node.js 20+ (for the dashboard)
- Optional: Docker and Docker Compose
- Optional for real APK parsing: `androguard`

## Quick start (backend)
```bash
cd services/api_gateway
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate
pip install -r requirements.txt
uvicorn services.api_gateway.app.main:app --reload --host 0.0.0.0 --port 8080
```
API docs: http://localhost:8080/docs

Upload an APK:
```bash
curl -F "file=@sample.apk" http://localhost:8080/api/scans
```
Check status:
```bash
curl http://localhost:8080/api/scans/SCAN_ID
```

## Dashboard
```bash
cd apps/analyst-dashboard
npm install
npm run dev
```
Open http://localhost:3000. Set `NEXT_PUBLIC_API_URL=http://localhost:8080` if needed.

## Docker
```bash
docker compose up --build
```
The default compose profile starts the API only. The dashboard can be started separately using the instructions above.

## Analysis limitations and safety
- APKs are treated as untrusted binary files and stored under `data/uploads`.
- This version does **not** execute APKs. Dynamic analysis is an interface/stub only; use a dedicated disposable emulator/sandbox in a controlled lab for future implementation.
- If Androguard is unavailable or cannot parse a sample, the analyzer reports that limitation rather than inventing metadata.
- The demo ML model uses synthetic data only. Its predictions and metrics are not evidence of real-world malware detection performance. Replace it with a model trained and evaluated on a documented, representative dataset before research claims.
- Heuristic findings are indicators for analyst review, not definitive malware verdicts.

## Project layout
See `apps/`, `services/`, `libs/`, `infra/`, `docs/`, and `tests/`.

## Research-quality next steps
1. Evaluate on a documented dataset with train/test separation and leakage controls.
2. Report precision, recall, F1, ROC-AUC, confusion matrix, and calibration.
3. Add isolated dynamic analysis and packet capture.
4. Move orchestration to RabbitMQ and persistence to PostgreSQL.
5. Add authentication, RBAC, audit logging, and secret management before deployment.

## License
MIT. See `LICENSE`.
