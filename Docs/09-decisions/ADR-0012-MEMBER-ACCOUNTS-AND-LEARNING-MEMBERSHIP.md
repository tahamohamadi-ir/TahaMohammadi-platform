# ADR-0012 — Member accounts, profiles and learning membership

Status: Accepted

Date: 2026-12-03

## Context

The platform has one identity model (`apps.users.User`, email as `USERNAME_FIELD`) and it
is used only for staff: the Django staff HTML under `/staff/`, which enforces TOTP, and the
admin SPA API under `/api/v1/admin/`, which enforces staff + verified OTP + CSRF + audit.
There is no non-staff identity at all.

The learning section (`Course`, `Chapter`, `Lesson`, XP and badges) keeps a reader's progress
in their own browser (`lx:v2` in `localStorage`, shape `LxStore` in
`Front-End/public-site/src/learning/progress.ts`). To carry progress to another device the
reader can create a random 12-character code; `LearningSync` stores a copy of that same JSON
document behind the code and nothing else — no account, no IP, no cookie (`Learning v2 P6-06`).

The owner asks for a real user-management, membership and user-profile system. Its first
purpose is to manage the learning section; other sections may use it later.

Constraints that are already settled and must not be re-litigated here:

- Accepted delivery topology is same-origin reverse proxy (`Docs/03-contracts/AUTH-CONTRACT.md`).
  Cross-origin cookies and CORS would need their own accepted topology decision, so member
  auth cannot assume them.
- Public content stays readable without JavaScript (workspace `AGENTS.md`).
- Authorization is enforced on the server; CSRF, MFA, rate limits and audit behaviour for the
  existing staff surfaces must stay intact (`Back-End/AGENTS.md`).
- `apps.content.Profile` is the owner's CV/profile content entity. It is not a user profile and
  the name is already taken.

## Decision

Add one new backend app, `apps.membership`, that owns the product relationship between a
person and the platform. `apps.users` keeps owning identity and credentials only.

Five decisions follow from that.

1. **One identity model, two privilege planes.** A member is a `users.User` row with
   `is_staff = False`. No second user table. The member login endpoint marks its session
   `member_session = True`, and the staff guards refuse any session carrying that flag, so the
   member login path can never reach `/api/v1/admin/` or `/staff/` even for a staff user's
   own credentials. Staff privilege is reachable only through the OTP-gated admin login.

2. **A profile entity separate from identity.** `membership.Account` is 1:1 with `User` and
   holds the profile, lifecycle state, consent and verification facts. Identity columns stay
   on `User`.

3. **Area-scoped membership as the extension seam.** `membership.Membership` is
   (account × area × role). `area` starts with `learning` only. A later section adds an `area`
   value and its own roles without a schema change to accounts or to the learning tables.

4. **The reader's progress document stays canonical; admin-facing rows are a projection.**
   `membership.MemberProgress` stores the exact `LxStore` JSON document with a `rev` counter
   and the same optimistic-concurrency contract as the anonymous code sync, so the tested
   client merge algorithm is reused unchanged and no reader can lose progress to a rewrite.
   `Enrollment` and `LessonCompletion` are derived from that document on every write by
   `apps.membership.projection`, which is deterministic, idempotent and replayable from the
   document alone (`manage.py rebuild_member_projections`). They exist so the admin can query,
   report and count; they are never the write path for the reader.

5. **Anonymous learning stays supported.** `LearningSync` is not removed and not deprecated by
   this ADR. An account can claim a code once (`POST /api/account/learning/claim-sync`), which
   merges that document into the account and deletes the code row.

The wire surface is three families, specified in `Docs/03-contracts/MEMBERSHIP-CONTRACT.md`:
`/api/account/*` (public, session + CSRF), `/api/account/learning/*` (member), and
`/api/v1/admin/members/*` (staff + OTP + CSRF + audit).

## Consequences

Positive:

- Member features cannot widen the staff attack surface: the member path is a separate router,
  a separate guard, and a session flag the staff guards reject.
- The learning client keeps one document, one merge algorithm and one concurrency contract for
  both anonymous codes and accounts; only the transport URL differs.
- Admin reporting gets real rows (per-course enrolment, completion, XP) without the reader's
  data path ever writing them.
- A second section needs an `area` value and a router, not a migration of accounts.

Negative and accepted:

- The projection can drift if a write path bypasses it. Mitigated by one write helper, the
  rebuild command, and a test that asserts rebuild output equals write-path output.
- Members and staff share one session cookie, so signing in as a member in the same browser
  ends a staff session. Accepted: the owner is a single person and the admin login is a
  deliberate, OTP-gated act.
- Storing a progress blob means per-lesson history is only as rich as the document. Accepted:
  the document is already the product's definition of progress.
- Email delivery is required for verification and password reset. With `EMAIL_HOST` unset the
  endpoints answer honestly (`503 EMAIL_UNAVAILABLE`) rather than pretending, matching the
  contact endpoint's existing behaviour.

## Verification

- `apps/membership/migrations/0001_initial.py` applies and `manage.py check` is clean.
- `tests/test_membership_accounts.py`, `tests/test_membership_learning.py`,
  `tests/test_membership_admin_api.py` pass, including: a `member_session` is refused by
  `_require_staff_session`; register and password-reset answers are byte-identical for a known
  and an unknown email; a stale `rev` returns 409 with the stored document; and
  `rebuild_member_projections` reproduces the write-path rows exactly.
- `Docs/03-contracts/MEMBERSHIP-CONTRACT.md` lists every endpoint, error code and rate limit
  actually implemented.
