# ADR-0014: Granular Content Access Control, Denied Visibility, and Explicit Deny Overrides

- **Status:** Accepted (2026-12-20)
- **Supersedes / Extends:** [ADR-0013](ADR-0013-ENTITLEMENTS-ACCESS-CONTROL-AND-CREDITS.md)
- **Applies to:** `TahaMohammadi-platform-backEnd`, `TahaMohammadi-platform-FrontEnd-adminPanel`, `TahaMohammadi-platform-FrontEnd-publicSite`

## Context

ADR-0013 introduced `AccessPolicy`, `Plan`, `MemberGroup`, `MemberGroupMembership`, and `Entitlement` in `apps/access/`. However, four gaps prevented per-item, per-user/group control across the platform:

1. `TargetType` lacked `project` and `book`.
2. `AccessPolicy` could not distinguish between **showing a locked item** (`show_locked`) and **hiding it completely** (`hide`) for unauthorized visitors.
3. `Entitlement` only modeled positive grants (`allow`), so staff could not block a specific user from one lesson when that user belonged to a group granted access to the parent course.
4. Public content APIs in `apps/api/api.py` did not enforce `AccessPolicy`, and the Astro SSG public site needed a leakage-free hydration contract.

## Decisions

### 1. Target types and inheritance chain
Extend `TargetType` with `project` and `book`. Keys remain locale-independent slugs so `fa` and `en` share one rule:

- `lesson` (`course/lesson`) → `chapter` (`course/chapter`) → `course` (`course`) → `section:learning`
- `chapter` (`course/chapter`) → `course` (`course`) → `section:learning`
- `course` (`course`) → `section:learning`
- `project` (`slug`) → `section:projects`
- `book` (`slug`) → `section:books`
- `article` (`slug`) → `section:writing`
- `feature` (`tool.feature`) → `tool` (`tool`)

### 2. Denied visibility (`AccessPolicy.denied_visibility`)
Add `denied_visibility` (`show_locked` default, `hide`):

- **`show_locked`:** Item appears in listings and sitemap with a lock indicator. Detail endpoints and static HTML return only safe metadata (plus optional preview when configured) and omit full body, story, private links, and media galleries.
- **`hide`:** Unauthorized visitors never see the item in listings, sitemap, RSS, or Pagefind search, and direct detail requests return **HTTP 404** to avoid leaking existence.

### 3. First-N-blocks preview (`AccessPolicy.preview_blocks`)
Add `preview_blocks` (`PositiveSmallIntegerField`, default `2`, range `1..20`). For `lesson` and `article` items with `preview_mode = "first_n_blocks"`, unauthorized responses truncate Markdown and Story payloads to at most `preview_blocks` top-level blocks (keeping fenced code blocks intact) and set `access.previewTruncated = true`.

### 4. Explicit deny overrides (`Entitlement.effect`)
Add `effect` (`allow` default, `deny`) on `Entitlement`. For any non-staff account, matching non-quota-exhausted entitlements are ranked by:

```text
(chain_index ASC, key_exact ASC, is_group ASC, is_allow ASC)
```

where `key_exact = 0` for an exact slug match and `1` for `*`, `is_group = 0` for a direct account entitlement and `1` for a group entitlement, and `is_allow = 0` for `deny` and `1` for `allow`. Consequently:

- A direct user `deny` on `lesson:x/y` overrides a group `allow` on `course:x` (or on `lesson:x/y`), returning `allowed=False, reason="explicit_deny"`, even when the base policy is `public` or `authenticated`.
- Sibling lessons (e.g., `lesson:x/z`) remain allowed via the group `allow`.
- Staff (`is_staff=True` on a non-`member_session` request) bypass restrictions.

### 5. Locked-item CTA scope
In this release, locked items present **sign-in (`?next=...`)** and **contact for access** actions only. Credits and checkout flows remain decoupled.

### 6. SSG + runtime hydration & caching contract
- Public items remain 100% static and readable without JavaScript.
- `show_locked` items ship static metadata + optional `first_n_blocks` preview + locked card only; no protected body enters static HTML. Logged-in members hydrate the full body live from the API.
- `hide` items are excluded from static builds, `sitemap.xml`, and Pagefind. Logged-in members discover authorized hidden items via `GET /api/account/private-catalog`.
- Any API response evaluated for an authenticated user or containing non-public items sets `Cache-Control: private, no-store` and `Vary: Cookie`.

### 7. Admin management surface
Extend `apps/api/admin_access.py` with:

- `GET /api/v1/admin/access/catalog`
- `GET /api/v1/admin/access/items/{target_type}/{target_key}`
- `POST /api/v1/admin/access/bulk-policy`
- `POST /api/v1/admin/access/bulk-entitlements`
- `GET /api/v1/admin/access/groups/{group_id}/detail`

## Delivery Sequence

1. **Phase 0 (`TahaMohammadi-platform`):** ADR-0014 (this document).
2. **Phase 1 (`Back-End`):** Schema migration, evaluator precedence, public API enforcement, private catalog, admin bulk endpoints, tests, OpenAPI snapshot refresh, and CMS deployment.
3. **Phase 2 (`admin-panel`):** Unified content catalog with bulk actions, item access drawer, group-centric manager, searchable content picker, inline editor access card.
4. **Phase 3 (`public-site`):** Lock cards with `first_n_blocks` previews, runtime list/detail hydration, authorized viewer for hidden items.
5. **Phase 4 (optional):** `X-Accel-Redirect` protection for private downloadable PDFs/attachments.
