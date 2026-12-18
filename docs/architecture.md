# Architecture

The lightweight release preserves the original service boundaries. The API Gateway accepts APK uploads and persists scan metadata. The Scan Orchestrator coordinates Hash Reputation, Static Analyzer, Inference Service, and Fusion Engine. Dynamic Analyzer and Notification Service are explicit extension points. SQLite and local file storage keep local setup straightforward.
