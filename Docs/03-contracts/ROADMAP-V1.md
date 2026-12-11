# ROADMAP-V1 — learning roadmap file, sync and public read contract

Status: **implemented on `feat/roadmaps` (2026-12-11), not yet merged or deployed**. Decision: [ADR-0014](../09-decisions/ADR-0014-LEARNING-ROADMAPS.md). Plan and UX rationale: [ROADMAPS-PLAN.fa.md](../01-product/learning-2026-11/ROADMAPS-PLAN.fa.md).

A roadmap is an ordered path of **stages**, each holding **steps** (nodes). A step says what to learn and links to this site's courses, chapters, lessons or another roadmap. Kinds: `subject` (for example "Mathematics for AI") and `role` (for example "Machine Learning Engineer").

## 1. Source of truth and flow

1. The file lives in the courses repo as `roadmaps/<slug>.yaml`; the file name is the slug.
2. CI runs `python scripts/roadmapkit.py check` (`check.yml`, and again in `sync.yml`).
3. After merge to `main`, `sync.yml` posts each file to `POST /api/learning/roadmap-sync?slug=<slug>&source=<repo@sha>` with `Authorization: Bearer $LEARNING_SYNC_TOKEN` (body: the UTF-8 YAML, at most 512 KB). `dryRun=1` validates only.
4. A new roadmap arrives as **draft**. The owner publishes or unpublishes it in the admin panel (Roadmaps page). Re-syncing a published roadmap keeps it published and requests a site build.
5. The public site reads it at build time. Nothing about roadmaps is fetched at runtime.

The parser `roadmap_doc.py` is byte-identical in `courses/scripts/` and `Back-End/apps/content/`; a backend test fails if the two copies differ.

## 2. File format (version 1)

```yaml
roadmap: 1                 # format version, required
slug: mathematics-for-ai   # must equal the file name
kind: subject              # subject | role
domain: math               # an id from curriculum/domains.json
position: 10               # optional sort key on the index page
reference:                 # optional; shown under "References", never copied
  - title: "…"
    url: https://…
    note: "…"
fa: { title, summary, audience? }
en: { title, summary, audience? }
stages:
  - id: foundations
    fa: { title }
    en: { title }
    nodes:
      - id: algebra                  # permanent: it is the public anchor #n-algebra
        importance: core             # core (default) | optional | choice
        choice: field                # required for choice; members of a group share it
        requires: [other-node-id]    # earlier nodes only
        fa: { label, summary? }
        en: { label, summary? }
        links:                       # one key per item
          - course: calculus
          - chapter: calculus/ch2
          - lesson: calculus/chain-rule
          - roadmap: another-roadmap
        resources:                   # at most 3, https only
          - { url, kind: book|course|article|video|tool, lang: fa|en, free: true, title }
```

Limits: title 80, summary 300, audience 200, stage title 60, step label 32, step summary 400, resource title 160, reference note 300 characters; at most 12 stages, 14 steps per stage, 120 steps per roadmap. Both locales are required for every text.

## 3. Errors and warnings

Errors stop the sync (HTTP 422, nothing stored): `RM_YAML`, `RM_FIELD`, `RM_LOCALE`, `RM_DUP_ID`, `RM_UNKNOWN_REQUIRES`, `RM_FORWARD_REQUIRES`, `RM_CYCLE`, `RM_CHOICE`, `RM_LINK`, `RM_URL`, `RM_TOO_LONG`, `RM_ROADMAP_CYCLE`.

Warnings are stored in the roadmap's link report and shown in the admin: `RM_EMPTY_NODE` (no link and no resource), `RM_LINK_UNKNOWN` (target does not exist; an error in the courses-repo CI), `RM_LINK_PLANNED` (target is a planned course in `course-catalog.json`).

The plan's `RM_LINK_UNPUBLISHED` warning was not built: whether a target is published in a locale is decided when the API is read (§4), not when the file is synced, so the admin preview per locale shows it instead.

Fixtures: [`fixtures/roadmap-v1/`](fixtures/roadmap-v1/) with `expected.json`; copies in both repos are checked against this folder.

## 4. Public API

- `GET /api/roadmaps/{locale}` → array of published roadmaps, sorted by `position` then slug: `slug`, `kind`, `domain`, `position`, `version`, `title`, `summary`, `audience`, `alternateAvailable` (the other locale has text), `stageCount`, `nodeCount`, `onSiteCount` (steps whose `contentState` is `on-site` or `partial`), `updatedAt`. It carries no steps; the site reads each detail at build time for the index cards' progress.
- `GET /api/roadmaps/{locale}/{slug}` → the full roadmap, 404 when missing or unpublished.

Each link is resolved against what is **published in that locale** when the request is served:

| field | meaning |
| --- | --- |
| `href` | site path, or `null` when the target is not published in this locale |
| `published` | `href !== null` |
| `lessonKeys` | published `course/lesson` keys the link covers: a lesson itself, a chapter's or course's published lessons, or every key of a linked roadmap. Progress uses all of them; lesson backlinks use only lesson and chapter links, so a whole-course step does not claim every lesson |

Each step has `contentState`: `on-site` (every link published), `partial`, `external` (only resources) or `none`.

Detail response (trimmed from a local run against the `mathematics-for-ai` draft):

```json
{
  "slug": "mathematics-for-ai", "kind": "subject", "domain": "math", "position": 10, "version": 1,
  "title": "Mathematics for AI", "summary": "…", "audience": "…", "alternateAvailable": true,
  "stageCount": 6, "nodeCount": 37, "onSiteCount": 26, "updatedAt": "2026-12-11T22:12:16Z",
  "reference": [{ "title": "Machine Learning roadmap (roadmap.sh)", "url": "https://roadmap.sh/machine-learning", "note": "…" }],
  "stages": [{
    "id": "foundations", "title": "Foundations",
    "nodes": [{
      "id": "algebra", "importance": "core", "choice": null,
      "label": "Algebra and equations", "summary": "…", "requires": [],
      "contentState": "on-site",
      "links": [{
        "kind": "chapter", "ref": "mathematical-prerequisites/ch1", "title": "…",
        "href": "/en/education/mathematical-prerequisites/#ch-ch1", "published": true,
        "lessonKeys": ["mathematical-prerequisites/real-numbers-and-fractions", "…"]
      }],
      "resources": []
    }]
  }]
}
```

Paths: course `/{loc}/education/{course}/`, chapter `/{loc}/education/{course}/#ch-{chapter}`, lesson `/{loc}/education/{course}/lessons/{lesson}/`, roadmap `/{loc}/roadmaps/{slug}/`.

## 5. Site routes and reader state

- `/{locale}/roadmaps/` and `/{locale}/roadmaps/{slug}/`, linked from the main menu right after Education (ADR-0014). The detail page carries a server-rendered SVG map (hidden below 760 px) and the same content as an ordered list, so it reads fully without JavaScript.
- Lesson pages and course home pages show which roadmaps include them.
- Reader progress stays in the existing `lx:v2` store. A step is **done** when all its lesson keys are done, **doing** when some are seen, **known** when the reader pressed "I know this" (`known[roadmap][nodeId] = time`). `known` merges by union, keeping the earliest time, and syncs with the rest of the blob; the server stores it unchanged.

## 6. Admin API

`GET /api/v1/admin/learning/roadmaps`, `GET /{slug}` (document, link report, per-locale preview), `POST /{slug}/publish`, `POST /{slug}/unpublish`. Staff session with OTP and CSRF, like the other admin learning routes.
