# Membership Contract

Authority: `Docs/09-decisions/ADR-0012-MEMBER-ACCOUNTS-AND-LEARNING-MEMBERSHIP.md`.
Error envelope: `Docs/03-contracts/ERROR-CONTRACT.md` (`{"code", "message", "field_errors"}`).
Owner repository: `BACKEND` (`Back-End/apps/membership`). Consumer: `PUBLIC`.

A member is a `users.User` row with `is_staff = false` plus a `membership.Account`.
Identity lives on `User`; everything else in this contract lives in `apps.membership`.

## 1. Entities

| Entity | Key | Purpose |
|---|---|---|
| `Account` | 1:1 `User` | Profile, lifecycle state, locale, consent, verification facts |
| `Membership` | (account, area) | Area-scoped role. `area` = `learning` today |
| `AccountToken` | (account, purpose) | Hashed single-use token: email verification, password reset, email change |
| `MemberProgress` | 1:1 `Account` | Canonical `LxStore` progress document + `rev` |
| `Enrollment` | (account, course) | Projection: state, counts, XP, activity |
| `LessonCompletion` | (account, lesson) | Projection: completion time, seconds, quiz score |

`Account.state`: `pending` (registered, email unverified) → `active` → `suspended` (staff
action, login refused) → `closed` (anonymized, terminal).

`Membership.role`: `learner`, `mentor`, `instructor`, `moderator`.
`Membership.state`: `active`, `suspended`.

`Enrollment.state`: `active`, `completed`, `archived`.

## 2. Public account surface — `/api/account/*`

Same-origin session cookie. Every unsafe method requires the `X-CSRFToken` header matching the
`csrftoken` cookie. Responses are `Cache-Control: no-store`. All paths are `noindex`.

| Method | Path | Auth | Result |
|---|---|---|---|
| GET | `/api/account/csrf` | — | `200 {csrfToken}`, sets the cookie |
| POST | `/api/account/register` | — | `202 {status:"pending"}` always (accepts optional `referralCode`, `inviteCode`) |
| POST | `/api/account/verify-email` | — | `200 {account}` / `400 TOKEN_INVALID` |
| POST | `/api/account/verification/resend` | — | `202 {status:"sent"}` always |
| POST | `/api/account/login` | — | `200 {account}` / `401 CREDENTIALS_INVALID` / `403 ACCOUNT_SUSPENDED` / `403 EMAIL_UNVERIFIED` |
| POST | `/api/account/logout` | member | `204` |
| GET | `/api/account/me` | member | `200 {account, memberships, groups, learning, entitlementsCount, credits, rewards}` |
| PATCH | `/api/account/me` | member | `200 {account}` |
| POST | `/api/account/avatar` | member | `200 {account}` / `422 INVALID_AVATAR` |
| DELETE | `/api/account/avatar` | member | `200 {account}` |
| GET | `/api/members/{handle}` | — | `200 {profile}` (active + `publicProfile=true` only) / `404` |
| POST | `/api/account/password` | member | `204`, rotates the session, drops the others |
| POST | `/api/account/password/reset` | — | `202 {status:"sent"}` always |
| POST | `/api/account/password/reset/confirm` | — | `204` / `400 TOKEN_INVALID` |
| POST | `/api/account/email` | member | `202 {status:"sent"}`, token goes to the new address |
| POST | `/api/account/email/confirm` | — | `200 {account}` / `400 TOKEN_INVALID` |
| GET | `/api/account/export` | member | `200` full own-data JSON |
| POST | `/api/account/close` | member | `204`, anonymizes and signs out |

Consumer: the admin panel's `/admin/members` screens (`Front-End/admin-panel`,
`src/lib/api/members.ts`). Their types are hand-written against this document until
the OpenAPI artifact is re-exported and re-pinned.

`register` body: `{email, password, displayName, locale, consent: true}`. It never reveals
whether the address exists: the response body and status are identical either way, and an
existing address receives a "you already have an account" mail instead of a second account.

`PATCH /api/account/me` accepts `displayName`, `handle`, `locale`, `timezone`, `bio`,
`publicProfile`, `marketingOptIn`, `avatarId`. Unknown fields are a `422 VALIDATION`.

## 3. Member learning surface — `/api/account/learning/*`

| Method | Path | Result |
|---|---|---|
| GET | `/api/account/progress` | `200 {rev, data}` |
| PUT | `/api/account/progress` | `200 {rev}` / `409 {rev, data}` when `rev` is stale / `422 INVALID_PROGRESS` |
| GET | `/api/account/learning/enrollments` | `200 {enrollments: [...]}` |
| GET | `/api/account/learning/progress-detail` | `200 {courses: [...], continueLesson}` |
| POST | `/api/account/learning/enroll` | `201 {enrollment}` / `404 NOT_FOUND` |
| POST | `/api/account/learning/unenroll` | `204` (archives; progress is kept) |
| POST | `/api/account/learning/claim-sync` | `200 {rev}` / `404 NOT_FOUND` |

`PUT /api/account/progress` carries the same contract as the anonymous code sync: `rev` must
equal the stored revision; a mismatch returns `409` with the stored document so the client
merges instead of overwriting. Bodies over 64 KB are refused with `413 PAYLOAD_TOO_LARGE`.
`data.v` must be `1` or `2`. Every accepted write reprojects `Enrollment` and
`LessonCompletion` for that account.

`claim-sync` body `{code}` merges an anonymous `LearningSync` document into the account and
deletes the code row. A code can be claimed once.

## 4. Admin surface — `/api/v1/admin/members/*`

Staff session + verified OTP + CSRF, and every mutation writes an `AuditLog` row with a
`member.*` action. No endpoint returns a password hash, a token, or a token hash.

| Method | Path | Result |
|---|---|---|
| GET | `/api/v1/admin/members` | paginated list; `q`, `state`, `area`, `role`, `course` filters |
| GET | `/api/v1/admin/members/stats` | counts by state, new members, active learners |
| GET | `/api/v1/admin/members/{id}` | account, memberships, enrollments, progress summary |
| PATCH | `/api/v1/admin/members/{id}` | `state`, `staffNotes`, `displayName` |
| POST | `/api/v1/admin/members/{id}/memberships` | grant or change an area role |
| DELETE | `/api/v1/admin/members/{id}/memberships/{area}` | revoke an area role |
| POST | `/api/v1/admin/members/{id}/verification/resend` | re-send the verification mail |
| POST | `/api/v1/admin/members/{id}/verify` | manually verify email (pending -> active) |
| GET | `/api/v1/admin/members/{id}/learning-detail` | per-course completed lessons & quiz scores |
| POST | `/api/v1/admin/members/{id}/enrollments` | enroll a member in a course by hand |
| POST | `/api/v1/admin/members/{id}/anonymize` | close + anonymize, irreversible |
| GET | `/api/v1/admin/members/{id}/progress` | the stored document, read-only |
| GET | `/api/v1/admin/courses/{course_id}/enrollments` | per-course enrolment and completion |

## 5. Error codes

Added by this contract, on top of the shared registry:

`CREDENTIALS_INVALID`, `ACCOUNT_SUSPENDED`, `ACCOUNT_CLOSED`, `EMAIL_UNVERIFIED`,
`EMAIL_TAKEN`, `HANDLE_TAKEN`, `TOKEN_INVALID`, `TOKEN_EXPIRED`, `PASSWORD_WEAK`,
`PASSWORD_MISMATCH`, `INVALID_PROGRESS`, `PAYLOAD_TOO_LARGE`, `RATE_LIMITED`,
`ALREADY_ENROLLED`, `EMAIL_UNAVAILABLE`, `CONSENT_REQUIRED`.

## 6. Rate limits

Cache-backed, keyed by IP and by account where noted. Exceeding one returns `429 RATE_LIMITED`.

| Action | Limit |
|---|---|
| register | 5 / hour / IP |
| login | 10 / 15 min / IP and 5 / 15 min / email |
| password reset request | 5 / hour / IP, 3 / hour / account |
| verification resend | 3 / hour / account |
| email change request | 3 / hour / account |
| progress write | 120 / 10 min / account |

## 7. Privilege boundary

The member login endpoint sets `member_session = True` on the session.
`apps.api.admin_common._require_staff_session` refuses any session carrying that flag with
`403 FORBIDDEN`, and `apps.security.mfa.MFAEnforcementMiddleware` refuses it under `/staff/`.
Staff privilege is reachable only through `/api/v1/admin/auth/login` or `/staff/login/`.

## 8. Data handling

- Tokens are 32 random bytes, stored only as a SHA-256 hash, single use. Verification 24 h,
  password reset 1 h, email change 1 h.
- A password change or reset rotates the session key and deletes the account's other sessions.
- `POST /api/account/close` and the admin anonymize action replace the email with
  `closed+{id}@invalid`, clear the profile text, unset the avatar, delete tokens and the
  progress document, keep the `Enrollment` rows with `account` detached where a report needs the
  count, and set an unusable password. It cannot be undone.
- `GET /api/account/export` returns the account, memberships, enrollments and the progress
  document — everything the platform holds about that member.
- `AuditLog.detail` for `member.*` actions carries the action, the member id and the status
  only. No email, no name, no token.

## 9. Duplicate email on registration & Mobile/OTP readiness (2026-12-11)

- `POST /api/account/register` explicitly checks whether any `User` (member or staff) already
  owns the email (case-insensitive) and returns `409 EMAIL_TAKEN` with a clear message instead of
  silently returning `202 pending`. Password reset (`POST /api/account/password/reset`) retains
  anti-enumeration.
- `Account` carries nullable unique `phone_number` (E.164, e.g. `+989123456789`) and
  `phone_verified_at`, and `TokenPurpose` includes `verify_phone` and `login_otp` (migration
  `membership.0002_account_phone_otp_ready`) so future SMS/OTP registration and sign-in
  (`POST /api/account/otp/request`, `POST /api/account/otp/verify` with SMS provider adapter and
  per-phone/per-IP throttling) plug in additively without schema rewrites.
