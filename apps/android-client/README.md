# Android Client (Kotlin starter)

This directory is reserved for the Kotlin/Jetpack Compose client. The initial integration contract is:

1. Calculate SHA-256 locally for display/integrity checks.
2. POST multipart `file` to `http://<api-host>:8080/api/scans`.
3. Poll `GET /api/scans/{scan_id}` until status is `completed` or `failed`.

Do not install or execute APKs selected for analysis. Add Android source modules here when implementing the mobile UI.
