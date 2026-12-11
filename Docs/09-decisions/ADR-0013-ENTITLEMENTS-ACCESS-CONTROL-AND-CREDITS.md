# ADR-0013 — Fine-grained entitlements, double-entry credits, promotions and server-verified gamification

Status: Accepted

Date: 2026-12-10

## Context

`ADR-0012` established member accounts (`apps.membership`), area-scoped learning roles, and the `LxStore` progress sync + deterministic projections (`Enrollment`, `LessonCompletion`). However:

1. Member accounts have no public navigation entry point or rich profile/progress hub on the public site, and lack avatar upload and optional public profiles.
2. There is no server-enforced access policy or entitlement layer to govern access per section, course, chapter, lesson, tool, service, or feature (such as future paid courses, cohorts, or 1-on-1 mentoring quotas).
3. Future compute-intensive tools (for example, external GPU speech-to-text services or AI assistants) require accurate multi-unit metering (`audio_second`, `token_1k`, `session`, `request`), two-phase reservation/settlement, currency valuations (`IRT`, `USD`), and internal service-to-service metering endpoints.
4. Growth mechanics (invite/discount/voucher codes, referral program, and spendable reward points earned from verified progress) cannot trust client-submitted `LxStore.game.xp` values without opening a cheat vector.

## Decision

Extend the backend cleanly along three decoupled apps alongside `apps.membership`:

1. **`apps.access` (Policy & Entitlements):**
   - `AccessPolicy` defines per-target rules (`section`, `course`, `chapter`, `lesson`, `article`, `tool`, `service`, `feature`) keyed by language-independent `slug`s so bilingual content shares one policy.
   - `evaluate_access()` resolves hierarchically (`lesson -> chapter -> course -> section -> default(public)` for learning; `feature -> tool -> default(public)` for tools), checking both direct `Entitlement`s and `MemberGroup` (cohort) `Entitlement`s, expiry, and `quota_total`/`quota_used`.
   - `Plan` defines reusable bundles (`included_scopes`, `monthly_credit_grant`, `duration_days`).

2. **`apps.credits` (Double-Entry Wallet & Multi-Unit Metering):**
   - `CreditWallet` holds three buckets (`promo`, `monthly`, `purchased`) plus `reserved_cached`. Debits drain `promo -> monthly -> purchased` inside row-locked atomic transactions (`select_for_update`).
   - `CreditLedgerEntry` is append-only and idempotent (`idempotency_key` unique, `PROTECT` foreign key so accounting survives account anonymization).
   - `CreditReservation` implements two-phase `held -> settled | released | expired` metering against `FeatureRateCard` (supporting `unit_type`, `unit_size`, `rounding_mode`, free daily/monthly quotas, and per-user/global daily spend caps) and `CreditValuation` (`IRT`, `USD`).
   - `/api/v1/internal/{access/evaluate,credits/reserve,credits/settle,credits/release}` provides `X-Service-Key` authenticated service-to-service endpoints for satellite compute servers.

3. **`apps.growth` (Promotions, Referrals & Server-Verified Rewards):**
   - `PromoCode` unifies `invite`, `credit_voucher`, `entitlement_grant`, and `discount` codes (including personal discount codes assigned to one account).
   - `ReferralConfig`, `ReferralCode`, and `ReferralEvent` reward both parties only after email verification (never during unverified registration, preserving `discard_registration()` safety).
   - `RewardPointWallet` and `RewardPointLedgerEntry` are written only by server-verified events (`apps.membership.projection` on new `LessonCompletion` or first `Enrollment` completion, verified referrals, or staff adjustments) with unique `idempotency_key`s so `rebuild_member_projections` never double-awards points.
   - `RewardCatalogItem` lets members convert verified points into personal discount codes, credit packs, or trial entitlements.

## Consequences

Positive:
- All existing courses remain `public` by default with zero breaking changes to static Astro rendering.
- Future payment gateways and AI/GPU microservices plug directly into `Entitlement`, `CreditWallet`, and `/api/v1/internal/*` without schema rewrites.
- Client-side XP tampering cannot mint spendable points, discounts, or credits.

Negative and accepted:
- Two additional Django apps (`apps.access`, `apps.credits`, `apps.growth`) increase admin surface area; mitigated by grouping them cleanly under `Access & Growth` in the admin SPA with full `AuditLog` coverage.
- Ledger foreign keys use `PROTECT`, requiring `close_account()` to anonymize `Account` PII in place rather than deleting rows.

## Verification

- Migrations for `apps.access`, `apps.credits`, and `apps.growth` apply cleanly and `manage.py check` passes.
- `pytest` verifies: hierarchical inheritance & overrides, cohort entitlements, quota consumption, atomic credit bucket drain, `reserve -> settle / release`, `X-Service-Key` internal auth, anti-self-referral, idempotent server-only point minting, and `member_session` isolation from `/api/v1/admin/*`.
- Public site and admin panel pass unit, build, no-JS, and accessibility checks in `fa` (RTL) and `en` (LTR) across Light and Dark themes.
