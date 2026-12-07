# Authentication Contract

- Public read endpoints do not require authentication.
- Admin endpoints use secure session authentication.
- State-changing requests require CSRF protection.
- Server-side permission checks are mandatory.
- Two-step sign-in (TOTP) is optional per account and switched from the admin
  panel (owner decision 2026-12-07). While it is on, privileged access requires a
  verified code; while it is off, the staff password session is enough.
- Recovery codes are hashed and shown only during generation.
- Authentication failures use the current safe response mapping in `ERROR-COMPATIBILITY-MATRIX.md` until a normalized envelope is adopted.
- The accepted pre-scaffold topology is same-origin reverse-proxy delivery. Cross-origin cookies, CORS, or API hosting require a separate accepted topology decision and browser evidence.

## Member authentication (ADR-0012)

- Members are non-staff users of the same identity model, authenticated by the
  same same-origin session cookie and CSRF check as the admin surfaces.
- The member login endpoint marks its session `member_session`. The staff guards
  and the `/staff/` MFA middleware refuse any session carrying that flag, so the
  member path cannot reach a staff surface even with a staff user's password.
- Member endpoints, their error codes and their rate limits are specified in
  `MEMBERSHIP-CONTRACT.md`.
