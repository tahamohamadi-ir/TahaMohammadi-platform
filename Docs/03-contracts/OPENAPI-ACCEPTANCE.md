# OpenAPI Acceptance — scaffold foundation

Status: **accepted for frontend scaffold foundation only**.

This acceptance locks the reviewed, source-generated snapshot for type generation and API-adapter foundation work. It does not approve owner facts, promoted media, fonts, production deployment, or a future breaking API change.

## Locked evidence

| Item | Value |
|---|---|
| Backend commit | `82e3984520154b60146009ae4a0d21eb5c30373e` |
| Settings used to generate | `config.settings.development` |
| Public schema | `docs/contracts/openapi/current/public-openapi.json` — SHA-256 `0f672693de28ed33286789e5119eb3226c062693fb15168b1aba5513c257c0a5` — 40 paths — version `0.4.0` |
| Admin schema | `docs/contracts/openapi/current/admin-openapi.json` — SHA-256 `1328f8244c5541f225648082891a0a1244961c0dead6692488992ac8c7606f09` — 47 paths — version `0.1.0` |
| Endpoint inventory | `docs/contracts/openapi/current/endpoint-inventory.md` — SHA-256 `618ab18826875a5f27357ab87a3917082291d2e8610959b18aa2f936a7f3aa96` — 103 operations |
| Access evidence | `tests/test_public_openapi.py` and `tests/test_admin_openapi.py`: 9 passing checks for anonymous public and verified staff-plus-OTP admin access |

## Binding client scope

- Public client base remains `/api/`; it must use the canonical endpoint families in `API-CONTRACT.md`.
- Admin client base remains `/api/v1/admin/`; admin docs/schema remain staff-plus-OTP protected.
- About fetches only `/api/profiles/{locale}/about` and renders an unavailable state when no published record exists.
- Locale-sensitive site text never comes from unlocalized `/api/site`.
- Search remains local-index only; Rebuild/Health is excluded from admin v1.

## Change control

Any schema or backend-source change that changes one of these hashes immediately reopens PS-05. Regenerate the snapshots, run the public/admin OpenAPI access tests, update the review report, and create a new acceptance record before regenerated client types are adopted.

## Addendum 2026-09-02 — admin API additions (G-E, G-G) and ADR-0006 phase 1 envelope

Status: **accepted addendum** (owner decisions G-E and G-G recorded in `Docs/10-tracking/DECISION-LOG.md`, 2026-09-02). This addendum re-locks the regenerated artifacts after two additive admin API changes and the ADR-0006 phase-1 error-envelope step. Public schema content is unchanged (same hash); only the admin schema and the endpoint inventory moved.

### Owner decisions implemented

- **G-E — media deletion.** `DELETE /api/v1/admin/media/{media_id}` added with a usage guard (gap documented in `Back-End/docs/contracts/ADMIN-ROUTE-RECONCILIATION.md`).
- **G-G — profile sibling-locale creation.** The legacy `POST /api/admin/profiles/{locale}/{slug}/siblings/{target_locale}` behavior (`apps/content/admin_api.py:admin_profile_create_sibling`) is migrated onto the accepted admin API as `POST /api/v1/admin/content/profile/{id}/sibling-locale`. The legacy route stays in place untouched; its deprecation remains a BACKEND-151 decision.

### New paths (admin schema)

| Operation | Guards | Response codes |
|---|---|---|
| `DELETE /api/v1/admin/media/{media_id}` | staff session + verified OTP (`401 AUTH_REQUIRED`, `403 FORBIDDEN`, `403 OTP_REQUIRED`), same-origin CSRF (`403 CSRF_FAILED`) | `200 {ok, id}`; `404 NOT_FOUND`; `409 MEDIA_IN_USE` (body extension key `usageCount`) when the row is referenced by any `MEDIA_REFERENCE_FIELDS` FK or composition-block JSON setting; deletion removes the DB row and the stored file and writes an audit row (`action="media.delete"`, `model_name="media"`) |
| `POST /api/v1/admin/content/profile/{id}/sibling-locale` | staff session + verified OTP, CSRF | `201 {editorUrl, profile}` (legacy projection: empty draft inheriting the source's slug, `translation_key`, and `updated_at`, `status=draft`); `404 NOT_FOUND` (unknown profile); `400 VALIDATION` (invalid target locale / same-locale target); `409 DUPLICATE` (sibling already exists for the translation family / slug conflict in the target locale); audit row `action="admin.profile.sibling_created"` (same action string as the legacy route) |

Stable-code registry: no existing code was renamed. `MEDIA_IN_USE` was **added** to the declare-once registry in `Back-End/apps/api/admin_common.py`. The legacy local codes (`INVALID_TARGET_LOCALE`, `PROFILE_LOCALE_EXISTS`, `SLUG_CONFLICT`) are **not** emitted on the new `/api/v1/` surface; the registry codes above replace them there. Deviation note: the legacy 409 `PROFILE_LOCALE_EXISTS` response carried an `editorUrl` extension key; the new-surface 409 uses the normalized envelope (`code`, `message`, `field_errors`) without `editorUrl`, because the AdminError handler does not carry surface extras and no consumer exists for the new endpoint yet. Success responses keep `editorUrl` exactly as the legacy route returned it.

### Regenerated artifacts (SHA-256)

Hashes are computed over CRLF-encoded bytes (same rule as the original acceptance; see `OPENAPI-ARTIFACT-CONTRACT.md` for the LF/CRLF provenance note). `scripts/verify_openapi_export.py` exits 0 with 3/3 MATCH against these values.

| Artifact | Old → New SHA-256 (CRLF) | Count |
|---|---|---|
| `public-openapi.json` | `0f672693de28ed33286789e5119eb3226c062693fb15168b1aba5513c257c0a5` (unchanged) | 40 paths, version `0.4.0` |
| `admin-openapi.json` | `1328f8244c5541f225648082891a0a1244961c0dead6692488992ac8c7606f09` → `60e5aba0e19426ced2b0386aad23cef388f5909c22294fd5799aea533cf13bfc` | 47 → 48 paths, version `0.1.0` |
| `endpoint-inventory.md` | `618ab18826875a5f27357ab87a3917082291d2e8610959b18aa2f936a7f3aa96` → `df2d1921d7fda90169dd5e1926a94c5d3e229be245ed6cac3a3abdb19fb70605` | 103 → 105 operations |

`PROVENANCE.json` records `scaffold-accepted`, source commit `edecc10188c207df88a3c7bceaf31dcd6fcfc5ec`, settings `config.settings.development`, generated 2026-09-02. `Back-End/tests/test_openapi_hash_drift.py` (which pins the accepted hashes) was updated to the new values.

### Access-test evidence

New tests (all written failing first, then passing):

- `tests/test_admin_media_api.py`: `test_delete_media_requires_auth`, `test_delete_media_requires_otp`, `test_delete_media_requires_csrf`, `test_delete_media_404`, `test_delete_media_in_use_409`, `test_delete_media_success_removes_row_file_and_audits`.
- `tests/test_admin_content_api.py`: `test_sibling_locale_requires_auth`, `test_sibling_locale_requires_otp`, `test_sibling_locale_requires_csrf`, `test_sibling_locale_unknown_profile_404`, `test_sibling_locale_invalid_target_locale_400`, `test_sibling_locale_same_locale_400`, `test_sibling_locale_creates_draft_sibling_201`, `test_sibling_locale_existing_sibling_409`, `test_sibling_locale_slug_conflict_409`.
- `tests/test_admin_api_auth.py` (ADR-0006 phase 1): `test_admin_error_envelope_includes_empty_field_errors`, `test_admin_error_envelope_keeps_fields_dual_key`.
- Pre-existing gate evidence still passing: `tests/test_public_openapi.py` + `tests/test_admin_openapi.py` (anonymous public / verified staff+OTP admin access) and `tests/test_openapi_hash_drift.py`.

### ADR-0006 phase-1 note (`field_errors` on AdminError responses)

Per ADR-0006 phase 1 (additive-key changes on existing endpoints), `_api_error_handler` in `apps/api/admin_common.py` now emits `field_errors` (always present; `{}` when empty; same dict-of-lists structure as `fields`) on every `AdminError` response, while `fields` continues to be emitted exactly as before (dual-key safety, ADR mapping row 1). The 409 `CONFLICT` conflict-extension handlers (`apps/api/admin_media.py`, `apps/api/admin_content.py`) also gained additive `field_errors: {}` (mapping row 2), and the new 409 `MEDIA_IN_USE` response includes it. No `request_id` is emitted or fabricated. Error responses are not documented in `admin-openapi.json` (no documented error schemas existed), so this step alone would not have changed artifact hashes; the hash movement in this addendum comes from the two new operations. No existing error fixture was edited.

### Compatibility / frontend impact / migration notes

- **Compatibility:** additive only. Existing admin operations keep their shapes, status codes, and stable codes verbatim; the success/error keys listed above are new or legacy-preserving. `DELETE` on `/api/v1/admin/media/{media_id}` and the new sibling-locale POST do not collide with existing routes.
- **admin-panel (ADMIN repo):** the media delete UX (workflow-map row 3) is now implementable against `DELETE /api/v1/admin/media/{id}` — the client must render the `409 MEDIA_IN_USE` + `usageCount` state and pass the CSRF header. The profile translation flow may target the new sibling-locale endpoint; `editorUrl` on 409 is not available there (see deviation note). New-surface error handling should read `field_errors` per ADR-0006.
- **public-site (PUBLIC repo):** no impact; the public schema and `/api/` surface are untouched (hash unchanged).
- **Migration notes:** no schema/data migration. The legacy sibling route remains functional until BACKEND-151 retires it; both surfaces write the same `admin.profile.sibling_created` audit action during the dual-surface period. Media deletion is permanent (row + stored file); the `usageCount` guard is the only protection — clients must confirm before calling.

## Addendum 2026-09-04 - owner approval queue surface and publication gate (BACKEND-210)

Status: **accepted addendum** (owner decisions recorded 2026-09-04 in the admin-panel workspace conversation: approval queue served from backend data - not a bundled static JSON - and the publication gate enforced on the server). This addendum re-locks the regenerated artifacts after one additive admin read endpoint, one additive response field pair, and one new stable error code on an existing operation. Public schema content is unchanged (same hash).

### Changes implemented

- **GET /api/v1/admin/approval-queue** (new path, admin read surface). Serves the owner approval queue from ContentSeedRecord rows imported by BACKEND-070 (per-content_id seed provenance: pproval_state, publication_state, isibility, derived isPublicationAllowed). Query state in {all, approved, not-approved}, default 
ot-approved; response {items, counts:{total, approved, notApproved}} where counts always cover every seed record. Guards: staff session + verified OTP. Read-only by design - approving is an owner decision, not a staff toggle.
- **Publication gate (ADMIN-280 / BACKEND-210).** POST /api/v1/admin/content/{entity}/{id}/transition with 	o=published now returns 409 APPROVAL_REQUIRED when a linked ContentSeedRecord exists and its three-part is_publication_allowed triple is not satisfied. Rows without seed provenance (admin-created content) publish without the gate: they are owner-authored through this admin. The same gate is enforced inside publish_scheduled_content (blocked rows are reported and skipped with a nonzero exit) so the scheduler cannot bypass it.
- **pprovalState projection (additive).** ContentListItemOut and ContentDetailOut gained pprovalState: string | null - the linked seed record's pproval_state, or 
ull for admin-created rows. List lookups are batched (one query per list page).

Stable-code registry: APPROVAL_REQUIRED **added** to the declare-once registry usage on the transition operation. No existing code renamed.

### Regenerated artifacts (SHA-256, CRLF rule)

| Artifact | Old -> New SHA-256 (CRLF) | Count |
|---|---|---|
| public-openapi.json |  f672693de28ed33286789e5119eb3226c062693fb15168b1aba5513c257c0a5 (unchanged) | 40 paths, version  .4.0 |
| dmin-openapi.json | 60e5aba0e19426ced2b0386aad23cef388f5909c22294fd5799aea533cf13bfc -> 5856a37dbefbae60ea5e27ed48a1a2ab37767c9352800fe389371ab94a94b49a | 48 -> 49 paths, version  .1.0 |
| endpoint-inventory.md | df2d1921d7fda90169dd5e1926a94c5d3e229be245ed6cac3a3abdb19fb70605 -> 452de5ab13f5e0b9ea57bf22cd7687ef04cadad96edb0fd2057918f7d8ffd7ef | 105 -> 106 operations |

PROVENANCE.json records scaffold-accepted, settings config.settings.development, generated 2026-09-04. Back-End/tests/test_openapi_hash_drift.py was updated to the new values.

### Tests (written failing first, then passing)

- 	ests/test_admin_approvals.py: 	est_approval_queue_requires_admin_otp, 	est_approval_queue_counts_and_default_filter, 	est_publish_blocked_without_owner_approval, 	est_publish_allowed_once_owner_triple_cleared, 	est_publish_allowed_without_seed_provenance, 	est_approval_state_exposed_in_list_and_detail, 	est_scheduled_publish_command_honors_gate.
- Pre-existing gate evidence still passing: 	ests/test_admin_content_api.py, 	ests/test_admin_content_write.py, 	ests/test_admin_revisions_schedule.py, 	ests/test_admin_bulk_archive.py, 	ests/test_admin_openapi.py, 	ests/test_openapi_hash_drift.py.

### Compatibility / frontend impact

- **Compatibility:** additive only; existing operations keep shapes and codes. The transition 	o=published on seed-linked rows changes behavior exactly as decided (was: always allowed).
- **admin-panel:** regenerates src/generated/admin-api.ts; the editor renders pprovalState, disables publish while it is not pproved, and maps APPROVAL_REQUIRED to the conflict kind; a new Approval queue page consumes the read endpoint.
- **public-site:** no impact (public schema unchanged).

## Addendum 2026-09-04b - seed policy projection (BACKEND-211 / ADMIN-281)

Status: **accepted addendum** (owner decision recorded 2026-09-04: the seed policy is persisted server-side and surfaced to the admin, not bundled statically). One additive response field on GET /api/v1/admin/site; no new path. Public schema unchanged (same hash).

### Changes implemented

- SiteSettings.seed_policy JSONField added (migration siteconfig.0004), written only by pply_seed_settings during the seed import; the admin PUT schema does not include it (verified by test).
- SiteSettingsOut gained seedPolicy: object | null - the raw supplement/seed-settings.json payload, so the site settings admin can label seed-managed surfaces (phone, city/country, CV/resume slots) instead of guessing.

### Regenerated artifacts (SHA-256, CRLF rule)

| Artifact | Old -> New SHA-256 (CRLF) | Count |
|---|---|---|
| public-openapi.json |  f672693de28ed33286789e5119eb3226c062693fb15168b1aba5513c257c0a5 (unchanged) | 40 paths |
| dmin-openapi.json | 5856a37dbefbae60ea5e27ed48a1a2ab37767c9352800fe389371ab94a94b49a -> 38ff4d81d454287bd0e6c437ad84bfada41255e8fa6acc13704144223014fd7a | 49 paths (unchanged count), version  .1.0 |
| endpoint-inventory.md | 452de5ab13f5e0b9ea57bf22cd7687ef04cadad96edb0fd2057918f7d8ffd7ef (unchanged) | 106 operations |

### Tests (written failing first, then passing)

- 	ests/test_admin_seed_policy.py: 	est_apply_seed_settings_persists_policy, 	est_missing_policy_file_leaves_seed_policy_empty, 	est_admin_site_response_carries_seed_policy, 	est_seed_policy_is_not_writable_via_update.
- 	ests/test_openapi_hash_drift.py re-pinned to the new admin hash.

## Addendum 2026-09-06 — product-v2 packet endpoints and audit-fix schema reconciliation (A01/A03/A04/A09)

Status: **accepted addendum**. This addendum re-locks the regenerated artifacts after the additive product-v2 packet surfaces (resolver, localized settings, collections, series detail, lessons, publication jobs, analytics) and the additive audit-fix schema reconciliations below. Change review is purely additive: 16 new paths, zero removed paths, zero changed operations on pre-existing paths (verified by path-level diff of HEAD vs regenerated schemas).

### New paths (public schema, +8)

| Operation | Packet | Guards / responses |
|---|---|---|
| `GET /api/v1/records/{locale}/resolve` | PU-03-resolver | Exact-locale published resolution, max 50 refs, I08 envelope errors |
| `GET /api/v1/site/{locale}` | PU-03-settings | Published localized settings or locale 404, no fallback |
| `GET /api/v1/collections/{locale}` + `GET /api/v1/collections/{locale}/{slug}` | PU-06-collection | Ordered public membership |
| `GET /api/v1/series/{locale}/{slug}` | PU-06-series | Ordered article members |
| `GET /api/v1/lessons/{locale}` + `GET /api/v1/lessons/{locale}/{courseSlug}/{lessonSlug}` | PU-05-lessons | Published parent+lesson guard, ordered neighbors |
| `POST /api/v1/analytics/events` | PU-20-events | Aggregate ingest; A09 registry/canonical/413 rules, I08 envelope errors |

### New paths (admin schema, +8)

| Operation | Packet |
|---|---|
| `GET /api/v1/admin/analytics` | PU-20-events |
| `GET\|PUT /api/v1/admin/content/project/{id}/case-study` | PU-04-project-evidence |
| `GET /api/v1/admin/content/{entity}/{id}/revisions/{revision_id}` | PU-07-revisions |
| `GET /api/v1/admin/publication-jobs`, `GET .../{id}`, `POST .../{id}/retry` | PU-07-jobs |
| `GET\|PUT /api/v1/admin/site/{locale}`, `POST .../publish` | PU-03-settings |

### Audit-fix schema reconciliations (additive, on the new paths)

- **A01:** `PublicationJobOut` gains `revokedPaths` (deny set: own detail/file URLs only; shared pages are rebuilt, never denied). Wire shape recorded in PRODUCT-INTERFACES-V2 §I06.
- **A09:** analytics ingest declares `400/403/413/422/429` `ErrorEnvelopeOut` responses (I08 envelope; schema-shape 422s enveloped for this route only, legacy routes untouched).
- **A03/A04/A08/A10:** behavior-only (exclusive claim, revision discipline, snapshot fallback reads, per-locale jobs, nonce-after-HMAC). No schema shape changes.

### Regenerated artifacts (SHA-256, CRLF rule)

| Artifact | Old → New SHA-256 (CRLF) | Count |
|---|---|---|
| `public-openapi.json` | `0f672693de28ed33286789e5119eb3226c062693fb15168b1aba5513c257c0a5` → `47980f8f1992d885398676cf984b80e7068c7aa8e8b8f76a856565ffc9033681` | 40 → 48 paths, version `0.4.0` |
| `admin-openapi.json` | `38ff4d81d454287bd0e6c437ad84bfada41255e8fa6acc13704144223014fd7a` → `1176c0696222f9ac4c86495446d1f00988bdfde19dd147e93ece29a61e973564` | 49 → 57 paths, version `0.1.0` |
| `endpoint-inventory.md` | `452de5ab13f5e0b9ea57bf22cd7687ef04cadad96edb0fd2057918f7d8ffd7ef` → `154a2c1bf950978f9a8332571098e4bfb2b815c9308a38426976e08dc002e4eb` | 106 → 124 operations |

`PROVENANCE.json` records `scaffold-accepted`, source commit `bd6682ea9dae7e5bf6957c36691dc3a94a00ea37`, settings `config.settings.development`, generated 2026-09-06. `Back-End/tests/test_openapi_hash_drift.py` re-pinned to the new values (LF-canonical hashes recorded alongside per `OPENAPI-ARTIFACT-CONTRACT.md`).

### Fixture reconciliation (from real responses, synthetic seed data)

- `tests/fixtures/contracts/public/{articles,publication,project}-detail.get.200.json` regenerated via `CONTRACT_FIXTURES_WRITE=1`. Semantic diff vs baseline: only the reviewed additive I03 metadata (`seo`, `alternates`, `relatedRecords`, nullable `story`); no removals, no invented fields. Each still validates against its OpenAPI component in-test.
- `tests/test_api.py` `ARTICLE_DETAIL_FIELDS` extended with the same reviewed keys (set stays exact); `tests/test_admin_content_write.py` schema entity set extended with the I05 `lesson`/`collection` registrations (set stays exact). No assertion was deleted to force green.

### Access-test evidence

- `tests/test_public_openapi.py` + `tests/test_admin_openapi.py`: 9 passing checks for anonymous public and verified staff-plus-OTP admin access (run 2026-09-06).
- `scripts/verify_openapi_export.py` exits 0 with 3/3 MATCH against the new record.

### Compatibility / frontend impact

- **Compatibility:** additive only. All pre-existing operations keep their paths, methods, shapes, and status codes.
- **public-site:** regenerate `src/generated/public-api.ts` from the accepted public snapshot and move the `public-310` pin to the new hash (PU-SYNC-public scope).
- **admin-panel:** regenerate admin consumer types from the accepted admin snapshot (PU-SYNC-admin scope).

## Addendum 2026-09-08 — featured/brand additive fields, featured bound 3→6, journey projection (owner-directed)

Status: **recorded from backend evidence; coordinator confirmation pending**.
This mirror records two same-day backend re-pins (both `scaffold-accepted` in
`Back-End/docs/contracts/openapi/current/ACCEPTANCE.json`, Backend CI green
on merge). No owner content decisions beyond the explicit continue/both
orders; no invented fields.

### Changes implemented

- **Featured/brand additive schema (PU-03-settings):** public
  `LocalizedSiteSettingsPublicOut` gains optional `featuredRecords`
  (`LocalizedFeaturedRecordOut`) and `brandMedia`; admin featured/brand
  shapes added. Purely additive (zero removed schema lines).
- **Featured-records bound 3→6:** admin `max_length` and the public
  `references[:6]` slice move together so Home can render three selected
  projects plus three selected publications. Regression test accepts 6
  end-to-end and rejects the 7th.
- **Journey projection:** new read-only `GET /api/v1/site/{locale}/journey`
  projecting the live-published `about` profile's experience/education
  entries as `{kind, title, subtitle, period}` (no snapshot fallback, 404
  fail-closed). No new admin surface.

### Regenerated artifacts (SHA-256, CRLF rule; backend record chain)

| Artifact | Old → New SHA-256 (CRLF) | Count |
|---|---|---|
| `public-openapi.json` | `f3115a5095097e7ccc12efba4c0c59b1f0258914c1ce8a83e867b3b207c33ec9` → `02dcfff0188cd2512853f3998f991be4b96d88d47d43f3404ffdc9452fc1c971` → `469bd51ed7e1e0d3bed7c64affaf9d488c8ee124da69496e8f5b8acc36eda914` | 48 → 48 → 49 paths, version `0.4.0` |
| `admin-openapi.json` | `135f14e5c7f03ba1aaee50fca76a54e55e0ed5a2e0360050a8939e837859208c` → `b529e29a9658822b6804c3d5b0be143692f68ddfa37e3b11d2c7fe6232a0deb5` → `274407a8fa3ad3b4b78c677bed76cc14871276468a70fb0d8542d0a637b1876b` | 57 paths, version `0.1.0` |
| `endpoint-inventory.md` | `154a2c1bf950978f9a8332571098e4bfb2b815c9308a38426976e08dc002e4eb` → `b4ca00dfa302130dd250211705637614b11e8761078b6f00fd2d160b581af166` | 124 → 125 operations |

Backend source: branch `cx/content-completion-2026-09-07`,
backend `main` at `e3a43bb` (PRs #3, #4, #5 merged, Backend CI green).
`Back-End/tests/test_openapi_hash_drift.py` re-pinned (CRLF + LF-canonical).

### Access-test and evidence

- `tests/test_public_openapi.py` + `tests/test_admin_openapi.py` + drift:
  green on the merging CI runs.
- Journey: `tests/test_product_profile_journey.py` 3/3 (shape/order,
  draft-locale fail-closed, empty). Featured: 6-accept/7th-reject test.
- Public-site consumed both snapshots the same day (PRs #9, #10, #11;
  public-site CI + Deploy staging green): structural nav fallback, journey
  wiring, regenerated `public-api.ts` (49 paths).

### Coordinator notes (open, not papered over)

- The 2026-09-06 table above lists different hashes
  (`47980f8f…`/`1176c069…`) than the backend record chain used here
  (`f3115a…`/`135f14e5…`). The backend chain is what Backend CI gates on
  and is verified byte-identical; the divergence predates this addendum
  and needs a coordinator ruling, not a silent rewrite.
- Admin-panel consumer-type regen (PU-SYNC-admin scope) is still open.
## 2026-09-18 addendum — Knowledge Atlas Plan A, Task 19 (Atlas public routes join the snapshot)

Status: **accepted for consumer re-pin** (backend snapshot regenerated and consumers re-pinned
in isolated contract worktrees; nothing pushed).

### Artifact hashes (2026-09-18, commit `bc0baa0`)

| Artifact | hash transition |
|---|---|
| `public-openapi.json` | `469bd51ed7e1e0d3bed7c64affaf9d488c8ee124da69496e8f5b8acc36eda914` → `bead273e13a6296030e3255b4a527e956cac8c09ccfff6b2c056df61bbf42139` (CRLF form; LF-canonical `469bd51e…`→`250c9a89d71381a9b29e39fc1a458a965ec3df4c2efd1535a0b8b7aa901536d2`) |
| `admin-openapi.json` | unchanged `274407a8…` (CRLF) / LF-canonical `e03cacb0…` — 57 paths, no Atlas CRUD (Plan B deferred by design) |
| `endpoint-inventory.md` | → `3dad8b12…`, 127 operations (49→51 public paths: `GET /api/atlas/{locale}`, `GET /api/atlas/preview`) |

Backend source: worktree `D:/Project/.atlas-worktrees/backend-plan-a`, branch
`feat/knowledge-atlas-domain-api`, Task 18 at `5eb7b42` + Task 19 snapshot commits
`7afd9ed`/`bc0baa0`/`14b8afe`. `Back-End/tests/test_openapi_hash_drift.py` re-pinned
(CRLF + LF-canonical + admin LF). Backend suite at HEAD: 1267 passed / 6 skipped.

### Access-test and evidence

- Backend: `/api/atlas/{locale}` (path param) and `/api/atlas/preview` (**Authorization
  header only — the capability token never appears in path or query**; documented
  in the exported operation description). No secret material in any artifact.
- public-site worktree `feat/knowledge-atlas-domain-api-contract` at `587957f`:
  regenerated `public-api.ts` (51 paths) via the repo's `generate:api-types` script;
  double pin (`openapi-hash.json` + `contracts/openapi.public.sha256`) =
  `bead273e…`; acceptedBackendCommit `bc0baa0`; consumer pins re-pinned
  (`product-api.contract.test.ts`, `src/test-harness/contract-fixtures.ts`
  CRLF + LF-canonical, `tests/fixtures/contracts/product-record-resolver.json`);
  vitest 21/21 green on the pin consumers.
- admin-panel worktree `a7aa0dd`: regenerated `admin-api.ts` (additive
  `LocalizedFeaturedRecordOut`/`brandMediaId`/`featuredRecords` from the existing
  admin siteconfig surface; no Atlas CRUD), pin hash updated; `tsc -b` green.

### Coordinator notes (open, not papered over)

- Atlas 200 response is a bare `dict` in django-ninja, so the generated TypeScript
  sees a generic object: recorded as a **non-blocking limitation carried to Plan C**
  (typed payload consumption), per the repo's runtime-validated posture
  (`apps/atlas/validation.py` fail-closed serving gate is the wire contract's enforcer).
- `mobileOverviewPriority` is the canonical field everywhere it is typed; the bare
  alternate `mobile_overview` appears nowhere in schema or generated types.

## Addendum 2026-09-19 — Atlas admin authoring additive schema (Plan B, Tasks 1-6)

- Additive re-pin of the **admin** snapshot only: `docs/contracts/openapi/current/admin-openapi.json`
  57 → **79 path templates** (+22 Atlas authoring templates: versions CRUD+lifecycle,
  layout recompute, bulk graph PUT, validate, activate, nodes/relations/groups CRUD,
  canonical-candidates picker, taxonomy CRUD, staff preview-token mint) and 26 new
  component schemas. THE PUBLIC SNAPSHOT IS UNTOUCHED (`bead273e…`, 51 paths) —
  the plan registers nothing on the public API for minting; the read-only public
  routes stay Plan A's accepted contract.
- **Additive-check evidence** (Task 7 step 2, stronger than the text-diff scan the
  plan asks for because the exporter rewrites the whole file): canonical
  sorted-key JSON comparison of OLD vs NEW proves **zero removed schemas, zero
  removed paths, zero surviving-path/schema content drift, zero top-level drift** —
  the '-' churn in `git diff` is formatting-only from the whole-file rewrite.
- New pins: admin CRLF sha256 `da597b5f…c9342`; LF-canonical `43b8a666…41dd3`;
  endpoint-inventory `f215d56b…62f` (161 operations; LF `67b26266…74be`);
  pathCount 57→79; sourceCommit `5ce30a1` (Task-6 tip).
- Gates at the worktree: `verify_openapi_export.py` MATCH ×3; drift
  (`test_openapi_hash_drift.py`) + access (`test_admin_openapi.py`) +
  permission-matrix gates **25 passed**; full backend suite 1328/6.
- admin-panel worktree `357476f`: regenerated `admin-api.ts` from the additive
  snapshot, `openapi-hash.json` (sha256, pathCount 79) and
  `acceptedAdminSchemaSha256` re-pinned; `product-contract.test.ts` 3/3,
  `tsc --noEmit` exit 0, lint/format clean (6 pre-existing react-refresh
  warnings untouched elsewhere), vitest 197/197.
- Atlas operations carry `OTP_REQUIRED`-style security posture identical to
  `/graph` (staff session + verified OTP, CSRF on mutations); the permission
  matrix gate enforces the shared baseline.

### Coordinator notes (carried, unchanged)

- Atlas 200 responses stay runtime-validated at the serving gate; generated TS
  remains generic for bare-dict shapes (non-blocking, carried to Plan C).


## Addendum 2026-11-01 — graph version duplicate (owner-directed)

Status: **accepted addendum** (owner request 2026-11-01: the Home graph — identity, fields, and
their projects/experiences — must be editable from the admin). One additive admin path,
`POST /api/v1/admin/graph/versions/{id}/duplicate`, copies any graph version into a new draft
because the active version is immutable and new versions start empty. Public schema unchanged.

| Artifact | sha256 (CRLF) | Count |
|---|---|---|
| `public-openapi.json` | `bead273e13a6296030e3255b4a527e956cac8c09ccfff6b2c056df61bbf42139` (unchanged) | 51 paths |
| `admin-openapi.json` | `e1c580ce7f36113ae04d263e464c427f6bee1dde639dfa31e3cff6a04b6663bd` | 80 paths |
| `endpoint-inventory.md` | `faf3ea5ce492539eaf00bb5e7ce919464a4cfbe22b58cddc27c797ae1787b913` | 162 operations |

`scripts/verify_openapi_export.py` reports 3/3 MATCH; `tests/test_openapi_hash_drift.py`,
`tests/test_admin_openapi.py` and `tests/test_public_openapi.py` pass. Backend branch
`feat/graph-duplicate-draft` (PR #7). The admin consumer (`duplicateGraphVersion`) already
ships in admin-panel PR #4.

## Addendum 2026-11-28 — Learning (owner-directed, additive only)

Public: `CourseListOut` gains `course_kind`, `source_title`, `source_authors`,
`source_edition`, `institution`, `term`, `lesson_count`, `chapter_count`;
`CourseDetailOut` gains `chapters` (`ChapterOut` with published `LessonCardOut`s) and
`glossary`; `LessonCardOut` gains `lessonKind`, `minutes`, `chapterSlug`;
`LessonDetailOut` gains `lessonKind`, `minutes`, `sourceRef`, `objectives`, `chapter`.
Admin: `/learning/courses/{id}/chapters` (GET, POST), `/chapters/reorder` (POST),
`/learning/chapters/{id}` (PATCH, DELETE), `/learning/courses/{id}/glossary` (GET, POST),
`/learning/glossary/{id}` (PATCH, DELETE) — 5 paths, 9 operations. Zero removals.

| Artifact | SHA-256 (CRLF) | Paths / operations |
| --- | --- | --- |
| public-openapi.json | `d5ab05c2b586577de0766086f75dba5fd2f4969c79d24454e13c4ce3b1a079ed` | 53 paths, 0.4.0 |
| admin-openapi.json | `e8bf8696a544f82a6d8fdc258e385bddbeeff3cc37648872d245e6925c3ea222` | 84 paths, 0.1.0 |
| endpoint-inventory.md | `da99476693acabd63080e0a1870622f7c71a21110f9e4a07bdd1723b2a7e8535` | 172 operations |

`tests/test_openapi_hash_drift.py`, `tests/test_public_openapi.py` and
`tests/test_admin_openapi.py` pass (20 passed). Backend branch `feat/learning`; the
public-site consumer re-pins in its own `feat/learning` branch.

## Addendum 2026-11-29 — Learning v2 phase 1 (owner-directed, additive only)

Public: `LessonDetailOut` gains `concepts` and `requires` (string lists). Admin:
`/learning/courses/{id}/import/preview` (POST), `/learning/courses/{id}/import/commit`
(POST), `/learning/lessons/{id}/review-checks` (PATCH),
`/learning/lessons/{id}/publish-pair` (POST), `/learning/lessons/{id}/learning`
(GET, PUT), `/learning/build-status` (GET) — 6 paths, 7 operations. Zero removals. An
earlier same-day addendum (in `ACCEPTANCE.json`) added `ChapterRefOut.position`.

| Artifact | SHA-256 (CRLF) | Paths / operations |
| --- | --- | --- |
| public-openapi.json | `448f388bce09357099707f4d45f2db699da8e53dafde34a80c7b8e15bcd76d5a` | 54 paths, 0.4.0 |
| admin-openapi.json | `ee4c8e7b9117a51a35462da43123630da785ae152cc05b0d1f32d85e6df6e4be` | 93 paths, 0.1.0 |
| endpoint-inventory.md | `537fbe8a9029600a54f25208c36fd9a87c9de9b0bb8106cfc370f11f635d2cf0` | 186 operations |

`tests/test_openapi_hash_drift.py`, `tests/test_public_openapi.py` and
`tests/test_admin_openapi.py` pass (20 passed). Backend PR
tahamohamadi-ir/TahaMohammadi-platform-backEnd#14; the public-site consumer re-pins in
tahamohamadi-ir/TahaMohammadi-platform-FrontEnd-publicSite#29.

## Addendum 2026-12-04 — ADR-0012 member accounts (owner-directed, additive only)

Public: `/api/account/` gains `csrf`, `register`, `verify-email`,
`verification/resend`, `login`, `logout`, `me` (GET, PATCH), `password`,
`password/reset`, `password/reset/confirm`, `email`, `email/confirm`, `export`,
`close`, `progress` (GET, PUT), `learning/enrollments`, `learning/enroll`,
`learning/unenroll` and `learning/claim-sync` — 19 paths. Admin:
`/api/v1/admin/members` (GET), `/members/stats`, `/members/{id}` (GET, PATCH),
`/members/{id}/membership` (POST, DELETE), `/members/{id}/verification/resend`,
`/members/{id}/anonymize`, `/members/{id}/enroll` and
`/courses/{id}/enrollments` — 10 paths. Zero removals; no existing schema or
stable error code changed. The member surface is specified in
`MEMBERSHIP-CONTRACT.md` and decided in
`../09-decisions/ADR-0012-MEMBER-ACCOUNTS-AND-LEARNING-MEMBERSHIP.md`.

| Artifact | SHA-256 (CRLF) | Paths / operations |
| --- | --- | --- |
| public-openapi.json | `5fca98bf684bf35285462e9286bfd75b5f13a744f8b3048551620611e024f9ee` | 75 paths, 0.4.0 |
| admin-openapi.json | `225ea270001704766480606f085ed81a25793e851e40d35a5054c85f065a0f79` | 110 paths, 0.1.0 |
| endpoint-inventory.md | `fb84a243e55f832242df56ebd4cc6fae8ff8802c903d0ed4527fd8cffb08f825` | 229 operations |

`scripts/verify_openapi_export.py` reports 3/3 MATCH. The OpenAPI, contract
fixture and drift tests pass (32 passed), ruff is clean and the backend suite
passes 1643 tests. Backend PR
tahamohamadi-ir/TahaMohammadi-platform-backEnd#23. The admin panel's member
client types stay hand-written against `MEMBERSHIP-CONTRACT.md` until a
consumer re-pin generates them from these artifacts.

## Addendum 2026-12-05 — Graph version duplicate (owner-directed, additive only)

One admin route, written on 1 November and merged five weeks later, which is
why the acceptance record conflicted and had to be re-locked rather than
merged:

- `POST /api/v1/admin/graph/versions/{version_id}/duplicate` — copies a graph
  version into an editable draft.

Admin paths 110 → 111, inventory operations 229 → 230, zero removals. The
public artifact is byte-identical, as it must be for an admin-only route.

| Artifact | sha256 (CRLF, as accepted) | Count |
| --- | --- | --- |
| `public-openapi.json` | `5fca98bf684bf35285462e9286bfd75b5f13a744f8b3048551620611e024f9ee` | 75 paths (unchanged) |
| `admin-openapi.json` | `4357af7a11ebdcfb5108a075348d5cea19208cf46faf8702045f44c66fef5de5` | 111 paths |
| `endpoint-inventory.md` | `e5eed86157f69ad581fc5033b318057e14bad7543e69e4f9bd00358013597bb0` | 230 operations |

Re-locked on the merged tree, `sourceCommit`
`202b58b8a6e582e666a805d72b4f590f75b8cb72`. `scripts/verify_openapi_export.py`
reports 3/3 MATCH; the backend suite passes 1646 tests and ruff is clean.
Backend PR tahamohamadi-ir/TahaMohammadi-platform-backEnd#7.

## Addendum 2026-12-07 — lesson list by course (owner-directed)

Status: **accepted addendum**. `GET /api/v1/admin/content/{entity}` gains the optional `course` query parameter (lessons only) and `ContentListItemOut` gains `courseSlug` and `courseTitle`. No new paths or operations; the public artifact is unchanged; additive only, zero removals. `admin-openapi.json` SHA-256 (CRLF) `1199f4f2…` → `4544b58565624424cb77dc24554b71e88ac1f63eafc3c43047e33e93b883f172`. Access tests and the drift gate passed; Backend PR #41.

## Addendum 2026-12-11 — ADR-0013 entitlements, credits, growth and extended member profiles (additive only)

Public paths 75 -> 88, admin paths 115 -> 148, inventory operations 234 -> 297 (additive only, zero removals).

| Artifact | sha256 (CRLF, as accepted) | Count |
| --- | --- | --- |
| \public-openapi.json\ | cd201c1d8b468b706c1d28e06fd18f6d0ba35cfad796640f9e7e49225494ec8\ | 88 paths |
| \dmin-openapi.json\ | \d5230012851a5639e89473eed34d85fa7f7d2153034d73de70e6dd702bd5b310\ | 148 paths |
| \endpoint-inventory.md\ | b25a4116dea1084a53a68628f0a25e665e5c5a0c5caf584163219170ec181ea\ | 297 operations |

Also adds server-to-server internal metering endpoints under \/api/v1/internal/*\ (\ccess/evaluate\, \credits/reserve\, \credits/settle\, \credits/release\), excluded from both public and admin OpenAPI schemas.

## Addendum 2026-12-11b — Learning roadmaps, ROADMAP-V1 (owner-directed, additive only)

Public paths 88 -> 90 (`GET /api/roadmaps/{locale}`, `GET /api/roadmaps/{locale}/{slug}`). Admin paths 148 -> 152 (`/api/v1/admin/learning/roadmaps`, `/{slug}`, `/{slug}/publish`, `/{slug}/unpublish`). Inventory operations 297 -> 303. Zero removals. The repo-sync endpoint `POST /api/learning/roadmap-sync` is a plain Django view behind the sync token and is not in either schema, like `/api/learning/repo-sync`.

| Artifact | sha256 (CRLF, as accepted) | Count |
| --- | --- | --- |
| `public-openapi.json` | `700effdd604b1b479fae6d1ec063411d711a0c6861b9766bd8ffbded13b7d70b` | 90 paths |
| `admin-openapi.json` | `1c2154f6a1dcae77b4deefcc65f76b8591634a38a96d3174ab6debc97ebb9437` | 152 paths |
| `endpoint-inventory.md` | `56b443f7010449080b766f5dd3f4f3556497c782d3e52405dd8b5b7e2901e8da` | 303 operations |

Canonical LF hash of the public artifact: `ef8249249672a75c6e2f2f96a9f185f3b242fe3ae66a627985504e25333478eb`. Contract: [ROADMAP-V1](ROADMAP-V1.md); decision: [ADR-0014](../09-decisions/ADR-0014-LEARNING-ROADMAPS.md).
