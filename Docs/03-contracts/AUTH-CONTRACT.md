# Authentication Contract

- Public read endpoints do not require authentication.
- Admin endpoints use secure session authentication.
- State-changing requests require CSRF protection.
- Server-side permission checks are mandatory.
- MFA is **not enforced** for any surface (owner decision, 2026-12-05). A
  correct password is the whole admin login, and no endpoint demands a verified
  TOTP session. Enrollment (`/api/v1/admin/auth/mfa/*`, `/staff/account/two-factor/`)
  and the device tables are deliberately kept so the requirement can be
  restored; see `Docs/09-decisions/ADR-0013-ADMIN-SECOND-FACTOR-DISABLED.md`.
- `OTP_REQUIRED` stays in the error registry as a reserved wire string, but no
  endpoint returns it.
- `LoginIn.otpToken` is still accepted on `/api/v1/admin/auth/login` and is
  ignored; `AdminUserOut.otpVerified` is now always `false`.
- Recovery codes are hashed and shown only during generation. They are no longer
  consumed at login.
- Authentication failures use the current safe response mapping in `ERROR-COMPATIBILITY-MATRIX.md` until a normalized envelope is adopted.
- The accepted pre-scaffold topology is same-origin reverse-proxy delivery. Cross-origin cookies, CORS, or API hosting require a separate accepted topology decision and browser evidence.

## Member authentication (ADR-0012)

- Members are non-staff users of the same identity model, authenticated by the
  same same-origin session cookie and CSRF check as the admin surfaces.
- The member login endpoint marks its session `member_session`. The staff guards
  and the `/staff/` boundary middleware refuse any session carrying that flag, so
  the member path cannot reach a staff surface even with a staff user's password.
  This boundary is unchanged by the 2026-12-05 removal of the second factor.
- Member endpoints, their error codes and their rate limits are specified in
  `MEMBERSHIP-CONTRACT.md`.
