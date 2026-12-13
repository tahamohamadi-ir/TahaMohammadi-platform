# LMD Bundle v2 — bilingual chapter bundle

Status: accepted for Learning v2 phase 1 (2026-11-29). Owner: coordination repo.
Implemented by `Back-End/apps/composition/lmd_bundle.py` (parser, parity, merge),
`apps/composition/lmd_lint.py` (lint), `lmd_bundle_check` (local command) and
`POST /api/v1/admin/learning/courses/{id}/import/{preview,commit}` (import API).
Fixtures: [`fixtures/lmd-bundle-v2/`](fixtures/lmd-bundle-v2/); a copy lives in
`Back-End/tests/fixtures/lmd-bundle-v2/` and must stay byte-identical.

Authoring source (2026-12-03): course content is written and reviewed in the public
repository `tahamohamadi-ir/tahamohamadi-website-courses` (one bundle file per chapter,
`glossary.lmd`, `AUTHORING.md`, `scripts/lmdkit.py`) and imported into the CMS, which
stays the live source. Keep `AUTHORING.md` there in step with this contract.

A bundle is one plain-text file holding one or more chapters and their lessons in
Persian and English. Lesson bodies are LMD v1 (see `Docs/01-product/learning-2026-11/LEARNING-PLAN.fa.md` §4).

## A. Structure

```text
@@@ bundle
version: 2
course: elementary-linear-algebra
@@@
@@@ chapter
slug: ch3
position: 3
source_ref: "Larson 8e, Ch. 3"
@@@
@@@ fa
title: دترمینان‌ها
summary: "…short LMD…"
@@@
@@@ en
title: Determinants
summary: "…"
@@@
@@@ lesson
slug: cofactor-expansion
chapter: ch3
kind: lesson
minutes: 25
source_ref: "§3.1"
concepts: [minor, cofactor]
requires: [det-2x2]
@@@
@@@ fa
title: بسط کوفاکتوری
summary: "…"
objectives:
  - "…"
@@@
## شهود
…Persian LMD body…
@@@ en
title: Cofactor expansion
summary: "…"
objectives:
  - "…"
@@@
## Intuition
…English LMD body…
```

- A line `@@@ <type>` opens a YAML header; a line that is exactly `@@@` closes it.
  Inside a code fence (```` ``` ```` or `~~~`), `@@@` lines are body text, not delimiters.
- Types: `bundle` (exactly once, first), `chapter`, `lesson`, `glossary`, and `fa` / `en`,
  which follow a `chapter` or `lesson` (each at most once per parent).
- After a lesson's `fa` or `en` header comes that locale's LMD body, up to the next
  `@@@ <type>` line. Chapters and the `bundle`, `chapter` and `lesson` headers have no body.
- Every chapter and lesson has both `fa` and `en`, unless the bundle header says
  `locales: [fa]` (Persian only).
- Lesson order in the bundle is lesson order in the chapter: the first lesson of a
  chapter gets `position: 0`, the next `1`, and so on.
- Header fields:
  - `bundle`: `version` (must be `2`), `course` (slug), optional `locales`.
  - `chapter`: `slug`, `position` (chapter number), optional `source_ref`.
  - `lesson`: `slug`, `chapter`, optional `kind` (`lesson` default, `review`, `exam`,
    `lab`), `minutes`, `source_ref`, `concepts` (list of slugs), `requires` (lesson slugs).
  - `fa` / `en`: `title` (required), optional `summary`, `objectives` (list).
  - `glossary` (2026-12-03): `terms`, a list of `{slug, fa, en, def_fa, def_en}`. No
    body, no `fa`/`en` headers. Import upserts `GlossaryTerm` rows for both locale
    courses (by slug); a full-course export (no `--chapter`) ends with this block.
    Errors: `MISSING_FIELD` (no `terms`, bad slug), `DUP_SLUG`, `MISSING_LOCALE`.

## B. Language-neutral data

- In the **Persian** body every fence (`quiz`, `cards`, `widget`, `conceptmap`) is complete.
- In the **English** body the same fence, with the same `id`, needs only its
  **translatable** fields. On import the other fields are copied from the Persian
  fence, so the stored English body is complete and the site compiler is unchanged.

| fence | translatable | neutral (from fa) |
|---|---|---|
| `quiz` | `prompt`, `choices`, `explain`, `hint`, `feedback`, `model_answer`, `rubric`, `labels`, `items`, `left`, `right`, `bins`, `lines` | everything else (`id`, `type`, `answer`, `tol`, `points`, `tags`, `review`, `draw_on`, …) |
| `cards` (each card, matched by `id`) | `q`, `a` | `id`, `kind` |
| `widget <name>` | `caption`, `alt`, `labels`, `presets`, `steps[].note` | everything else |
| `diagram` | `caption`, `alt`, `items[].label` / `items[].text` (by order) | geometry |
| `chart` | `caption`, `alt`, `x`, `series[].name` | `series[].values` (must match) |
| `derive` | `steps` (whole list, written in both) | `id` |
| `conceptmap` (matched by order) | `nodes[].label` | `nodes[].id`, `edges` |

- An English fence may repeat a neutral field; if its value differs from Persian the
  import fails with `NEUTRAL_MISMATCH`.

## C. Errors

| code | meaning |
|---|---|
| `BAD_STRUCTURE` | headers out of order, unknown type, unclosed header, text where no body is allowed, second `bundle` |
| `YAML_ERROR` | a header is not valid YAML or not a mapping |
| `MISSING_FIELD` | a required header field is missing or `version` is not 2 |
| `MISSING_LOCALE` | a chapter or lesson lacks `fa` or `en` |
| `DUP_SLUG` | a chapter or lesson slug repeats in the bundle |
| `UNKNOWN_CHAPTER` | a lesson's `chapter` is neither in the bundle nor in the course |
| `UNKNOWN_REQUIRES` | a `requires` slug is neither in the bundle nor in the course |
| `LMD_INVALID` | a body fails LMD validation (with locale and bundle line) |
| `DUP_ID` | a fence id repeats across the bundle (per locale) |
| `STEP_COUNT` | fa and en have a different number of `##` steps |
| `CONTAINER_SEQ` | fa and en open different container directives, in order |
| `FENCE_SEQ` | fa and en have different (fence, id) sequences |
| `NEUTRAL_MISMATCH` | an English fence changes a neutral field |

## D. Warnings (lint, `kind: lesson` only)

| code | rule |
|---|---|
| `LINT_NO_STAGE` | at least one `:::stage` holding a widget |
| `LINT_FEW_QUIZ` | at least 3 quizzes |
| `LINT_QUIZ_VARIETY` | at least 2 quiz types |
| `LINT_NO_STEPS` | every `::::example` has a `:::solution` with a numbered list |
| `LINT_NO_HINT` | every `::::exercise` has at least one `:::hint` |
| `LINT_NO_PITFALL` | at least one `:::pitfall` |
| `LINT_NO_SUMMARY` | a `:::summary` |
| `LINT_FEW_CARDS` | at least 3 review cards |
| `LINT_NO_ALT` | every widget and `::figure` has `alt` or `caption` |
| `LINT_LONG_TEXT` | more than 3 plain paragraphs in a row without a box, display math or fence |
| `LINT_NO_PREDICT` | at least one `:::predict` (disabled until Learning v2 P3-02) |

## E. Check result (API and local command share it)

```json
{
  "ok": false,
  "chapters": [{"slug": "ch3", "action": "create", "locales": ["fa", "en"]}],
  "lessons": [
    {"slug": "cofactor-expansion", "chapter": "ch3", "action": "create",
     "locales": {"fa": {"id": null, "status": null}, "en": {"id": null, "status": null}},
     "errors": [{"code": "FENCE_SEQ", "locale": "en", "line": 88, "message": "…"}],
     "warnings": [{"code": "LINT_FEW_QUIZ", "locale": "fa", "line": null, "message": "…"}]}
  ],
  "errors": [{"code": "DUP_SLUG", "locale": null, "line": 12, "message": "…"}]
}
```

- `action`: `create`, `update`, `unchanged`, or `blocked` (a published lesson; revert it
  to draft first). The local command, which has no database, reports `create`.
- `line` is a line in the bundle file. `ok` is true when there are no errors anywhere.

## Course repository transport (2026-12-13)

The machine-authenticated POST /api/learning/bundle-sync accepts legacy UTF-8 LMD or an application/json envelope with bundle (unchanged LMD string) and metadata. The latter is the courses workflow default. The URL course must match metadata.slug. Send title and description as nonempty fa/en pairs, level as a CMS course level, and source with title, optional authors and optional edition. Omitted authors and edition clear those values. Only those six editorial fields per locale are repository-owned. Neither course lifecycle nor admin-only fields are part of metadata. The body limit remains 8 MiB.

With dryRun=1 the report previews differing fields for existing rows under metadata by locale. Invalid metadata or LMD stops the import. Changes commit together. Published course edits refresh the snapshot and request a build. No change to public OpenAPI, administrative import or roadmap publishing. For rollback restore the plain LMD sender first. Reverting code alone does not undo metadata already synchronized.
