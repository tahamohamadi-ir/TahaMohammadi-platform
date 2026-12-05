# PU-27-portfolio-content — Evidence-backed portfolio refresh preparation

Owner: **ROOT**. Status: **IMPLEMENTED_UNREVIEWED**. Owner request: 2026-10-23, audit, correct the supplied assessment and execute supported content work.

Dependencies: PU-02 (DOC_COMPLETE). This packet prepares content using existing interfaces. It grants no acceptance to implementation dependencies.

## Exact write allowlist

- `Docs/01-product/portfolio-refresh-2026-10-23/AUDIT-AND-ROADMAP.fa.md` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/PROJECT-PAGES.fa-en.md` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/content-records.json` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/CMS-CORRECTIONS.json` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/SOURCES.json` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/verify-package.py` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/VALIDATION.json` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/HANDOFF.md` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/WEBSITE-MASTER-CV.fa-en.json` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/CV-RELEASE.json` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/CMS-CREATE-DRAFTS.plan.json` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/CMS-UPLOAD-CVS.plan.json` — NEW
- `Docs/01-product/portfolio-refresh-2026-10-23/DEPLOYMENT-ACCESS.md` — NEW
- `PROJECT-STATUS.md`

Coordinator-only register updates: execution-tasks.json, EXECUTION.md, PROJECT-STATUS.md and MASTER-TASK-LIST.md. These do not advance pre-existing acceptance gates.

## Implementation plan

1. Verify live pages/API, GitHub README/CI, source CV facts and SSH availability; distinguish observation from owner report.
2. Prepare three complete bilingual project records in the existing seed schema, with source hashes, scientific limitations and draft publication states.
3. Record targeted CMS corrections for dates, unpublished manuscripts, current study admission and CV selection. Never overwrite the historical seed or upload a private master CV.
4. Validate schema and import in a disposable SQLite database: six mapped drafts, no public exposure, dry-run rollback and owner-edit preservation on rerun.
5. Map remaining implementation to existing active leaf packets. Publication and visual acceptance remain separate.

No runtime code, API/schema changes, source-PDF edits, employer-data exports or production mutations belong to this packet. Publication requires verified facts, reviewed wording, valid CMS access, deploy access and a recoverable release.

Stop: **PU-27-portfolio-content_HANDOFF_READY**.
