# Access, Credits, Promotions & Rewards Contract

Authority: `Docs/09-decisions/ADR-0013-ENTITLEMENTS-ACCESS-CONTROL-AND-CREDITS.md`.
Error envelope: `Docs/03-contracts/ERROR-CONTRACT.md` (`{"code", "message", "field_errors"}`).
Owner repository: `BACKEND` (`apps/access`, `apps/credits`, `apps/growth`). Consumers: `PUBLIC`, `ADMIN`, satellite compute services.

## 1. Access & Entitlements (`/api/account/*`, `/api/v1/admin/*`)

- `target_type` / `scope_type`: `section | course | chapter | lesson | article | tool | service | feature` (plus `plan` on `Entitlement.scope_type`).
- `target_key` / `scope_key`: language-independent slug or identifier (e.g. `calculus`, `calculus/ch-1`, `calculus/limits`, `stt.transcribe.hq`, `mentoring.1on1`).
- `access_mode`: `public | authenticated | entitled | credit_gated | staff_only`.
- Inheritance order:
  - `lesson` -> `chapter` -> `course` -> `section:learning` -> `default(public)`
  - `chapter` -> `course` -> `section:learning` -> `default(public)`
  - `course` -> `section:learning` -> `default(public)`
  - `article` -> `section:writing` -> `default(public)`
  - `feature` (`<tool>.<action>`) -> `tool:<tool>` -> `default(public)`

### Member Endpoints
| Method | Path | Auth | Result |
|---|---|---|---|
| GET | `/api/account/entitlements` | member | `200 {groups, entitlements}` |
| POST | `/api/account/access/check` | optional member | `200 {decisions: [...]}` |

### Admin Endpoints (Staff + Verified OTP + CSRF + AuditLog)
| Method | Path | Result |
|---|---|---|
| GET / POST | `/api/v1/admin/access/policies` | List / upsert `AccessPolicy` |
| PATCH / DELETE | `/api/v1/admin/access/policies/{id}` | Update / remove override |
| GET / POST | `/api/v1/admin/access/groups` | List / create `MemberGroup` |
| PATCH / DELETE | `/api/v1/admin/access/groups/{id}` | Update / delete `MemberGroup` |
| GET / POST | `/api/v1/admin/plans` | List / create `Plan` |
| PATCH / DELETE | `/api/v1/admin/plans/{id}` | Update / deactivate `Plan` |
| GET / POST | `/api/v1/admin/members/{id}/entitlements` | List / grant individual `Entitlement` |
| DELETE | `/api/v1/admin/members/{id}/entitlements/{ent_id}` | Revoke `Entitlement` |
| POST / DELETE | `/api/v1/admin/members/{id}/groups` | Add / remove group membership |

## 2. Credits & Multi-Unit Metering (`/api/account/wallet*`, `/api/v1/admin/credits*`, `/api/v1/internal/*`)

- Wallet buckets drain in order: `promo -> monthly -> purchased`.
- `available = promo + monthly + purchased - reserved`.
- Supported `unit_type`: `request | token_1k | audio_second | character_1k | mb | session | service_minute | custom`.

### Member Endpoints
| Method | Path | Auth | Result |
|---|---|---|---|
| GET | `/api/account/wallet` | member | `200 {wallet, valuations}` |
| GET | `/api/account/wallet/ledger` | member | `200 {items, page, pageSize, total}` |

### Internal S2S Endpoints (`X-Service-Key`, constant-time verified against `INTERNAL_SERVICE_KEYS`)
| Method | Path | Result |
|---|---|---|
| POST | `/api/v1/internal/access/evaluate` | `200 {decision}` |
| POST | `/api/v1/internal/credits/reserve` | `200 {reservationId, heldAmount, freeUnitsApplied, expiresAt}` |
| POST | `/api/v1/internal/credits/settle` | `200 {settledAmount, refundedAmount, balanceAfter}` |
| POST | `/api/v1/internal/credits/release` | `200 {releasedAmount, balanceAfter}` |

### Admin Endpoints (Staff + Verified OTP + CSRF + AuditLog)
| Method | Path | Result |
|---|---|---|
| GET | `/api/v1/admin/members/{id}/wallet` | Wallet summary + recent ledger |
| POST | `/api/v1/admin/members/{id}/credits/adjust` | Credit or debit with mandatory `reason` |
| GET / POST | `/api/v1/admin/credits/valuations` | List / set `CreditValuation` (`IRT`, `USD`) |
| GET / POST | `/api/v1/admin/credits/rate-cards` | List / create `FeatureRateCard` |
| PATCH / DELETE | `/api/v1/admin/credits/rate-cards/{id}` | Update / delete `FeatureRateCard` |
| GET | `/api/v1/admin/credits/ledger` | Global filterable ledger |

## 3. Promotions, Referrals & Gamification (`/api/account/*`, `/api/v1/admin/*`)

### Member Endpoints
| Method | Path | Auth | Result |
|---|---|---|---|
| POST | `/api/account/promos/redeem` | member | `200 {redemption}` (for `credit_voucher`, `entitlement_grant`, `invite`) |
| POST | `/api/account/promos/validate` | member | `200 {valid, discountAmount, finalAmount}` (for `discount` preview) |
| GET | `/api/account/promos/mine` | member | `200 {items}` (personal promo codes) |
| GET | `/api/account/referrals` | member | `200 {code, config, stats, items}` |
| GET | `/api/account/rewards` | member | `200 {wallet, catalog, ledger, redemptions}` |
| POST | `/api/account/rewards/{slug}/redeem` | member | `200 {redemption, wallet}` |

### Admin Endpoints (Staff + Verified OTP + CSRF + AuditLog)
- `GET/POST /api/v1/admin/promotions/codes`, `POST /api/v1/admin/promotions/codes/bulk`, `PATCH/DELETE /api/v1/admin/promotions/codes/{id}`, `GET /api/v1/admin/promotions/codes/{id}/redemptions`
- `GET/PUT /api/v1/admin/promotions/referral-config`, `GET /api/v1/admin/promotions/referrals`, `POST /api/v1/admin/promotions/referrals/{id}/reject`
- `GET /api/v1/admin/members/{id}/points`, `POST /api/v1/admin/members/{id}/points/adjust`
- `GET/PUT /api/v1/admin/rewards/rules`, `GET/POST /api/v1/admin/rewards/catalog`, `PATCH/DELETE /api/v1/admin/rewards/catalog/{id}`, `GET /api/v1/admin/rewards/redemptions`

## 4. Error Codes & Rate Limits

Error codes added on top of `MEMBERSHIP-CONTRACT.md`:
`ACCESS_DENIED`, `ENTITLEMENT_REQUIRED`, `QUOTA_EXHAUSTED`, `INSUFFICIENT_CREDITS`,
`DAILY_SPEND_CAP_EXCEEDED`, `RESERVATION_NOT_FOUND`, `RESERVATION_INVALID_STATE`,
`PROMO_INVALID`, `PROMO_EXPIRED`, `PROMO_EXHAUSTED`, `PROMO_ALREADY_USED`,
`PROMO_NOT_APPLICABLE`, `SELF_REFERRAL_FORBIDDEN`, `INSUFFICIENT_POINTS`,
`REWARD_OUT_OF_STOCK`, `REWARD_LIMIT_REACHED`, `INVALID_AVATAR`.

Additional rate limits:
- `avatar_upload`: 5 / hour / account
- `promo_redeem`: 10 / hour / account, 20 / hour / IP
- `promo_validate`: 30 / 10 min / account
- `reward_redeem`: 10 / hour / account
- `public_member_profile`: 60 / min / IP
