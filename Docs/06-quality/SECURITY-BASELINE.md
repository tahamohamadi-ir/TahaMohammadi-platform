# Security Baseline

- No secrets in Git.
- Secure, HttpOnly, SameSite cookies in non-local environments.
- CSRF checks on state changes.
- Server-side authorization on every admin action.
- Argon2 password hashing.
- MFA enrollment exists for privileged accounts but is **not enforced** since
  2026-12-05 (owner decision, ADR-0013). A password alone reaches every admin
  surface; CSRF, the staff check, the member-session boundary, login rate
  limiting and the audit log are unchanged.
- Upload MIME sniffing and size limits.
- Sanitized rich text.
- Published-only anonymous projections.
- Structured logs without credentials or content secrets.
- Dependency and secret scanning in CI.
