# ADR-0014 — Learning roadmaps as a main-menu section

Status: Accepted (owner, 2026-12-11)

## Context

The owner wants roadmap.sh-style paths ("what to learn, in what order") next to Education, linking steps to the site's own courses, chapters and lessons, with lessons linking back. The plan ([ROADMAPS-PLAN.fa.md](../01-product/learning-2026-11/ROADMAPS-PLAN.fa.md)) recommended a tab under Education (D1-a). The owner chose a separate main-menu item beside Education ("یعنی بخش roadmap جدید اضافه شه").

Constraints: content is authored in the courses repo and gated by the CMS; public pages are static and must read without JavaScript; fa and en stay equivalent; no new fonts, WebGL or large client bundles.

## Decision

Roadmaps are a top-level public section at `/{locale}/roadmaps/`, shown in the main menu right after Education. They are authored as YAML in the courses repo (ROADMAP-V1), synced to a draft `Roadmap` row, published by the owner in the admin panel, and rendered at build time.

The plan's other open questions (§10, D2–D6) were not answered separately. The implementation follows the plan's recommendation for each; each is open to owner review before the first roadmap is published:

| # | Question | As implemented |
| --- | --- | --- |
| D1 | Where in navigation? | **Owner decision:** main-menu item right after Education. |
| D2 | How are planned courses shown? | Kept as a step marked "not on this site yet", with outside resources if given; no dates and no "coming soon". |
| D3 | Which two roadmaps first? | Drafts of *Mathematics for AI* and *Machine Learning Engineer*. Both are drafts until the owner publishes them. |
| D4 | Outside resources allowed? | Yes, at most three per step, https only. |
| D5 | How is a new roadmap published? | Like a lesson: it syncs as a draft and the owner publishes it in the admin panel. |
| D6 | Progress and "I know this" in the first release? | Shipped with the first release rather than a later phase, because the owner asked for the whole plan at once. It is client-side only and adds an optional `known` field to the `lx:v2` store. |

## Consequences

- The menu has seven items. When the CMS manages the menu, the site inserts the Roadmaps link after Education so the section is never orphaned; the owner can still add it in the CMS explicitly.
- Links resolve against published content per locale, so a step whose course is planned says "not on this site yet" instead of linking nowhere.
- Node ids become public anchors; renaming one breaks links and reader marks, so authoring rules treat them as permanent.
- Roadmap.sh is a reference only; stages and wording are the site's own.

## Verification

- Back-End `tests/test_roadmaps.py`; courses repo `scripts/test_roadmapkit.py`; public-site roadmap tests.
- Main menu shows "نقشهٔ راه" / "Roadmaps" after Education; `/fa/roadmaps/` and a detail page render in light and dark, RTL and LTR (local check 2026-12-11).
- Owner visual review before the first roadmap is published.
