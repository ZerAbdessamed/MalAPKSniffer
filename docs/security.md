# Security notes

- Treat all APKs as untrusted input.
- This release never executes uploaded APKs.
- Run the API in a restricted environment and do not expose it publicly without authentication, TLS, rate limiting, and hardened storage.
- Configure upload limits and storage permissions.
- The demo model is synthetic and must not be used to make operational security decisions.
