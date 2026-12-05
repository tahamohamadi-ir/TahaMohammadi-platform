# PU-27-portfolio-content handoff

State: prepared locally, not owner-accepted, not published. Stop: **PU-27-portfolio-content_HANDOFF_READY**.

2026-10-23 continuation: owner explicitly instructed completing publication and an SSH-free management channel if needed. The existing HTTPS API is reused by new BACKEND leaf `PU-28-agent-cms-bridge`; see [current access evidence](DEPLOYMENT-ACCESS.md). Six draft-create operations and three hash-pinned PDF uploads now have offline-validatable plans. No production mutation has occurred; an existing valid CMS MFA login is still missing, and browser JS/CSS requests close at the correct sign-in route.

Base ROOT commit: `f6a2d7a95ef3d10d3af1783a5c8bfe9f0d432c27`. Changes are uncommitted.

- Corrected the incoming assessment using direct live GETs, connected GitHub repositories/README/CI, supplied CVs, admission evidence and a bounded private EAM architecture review.
- Prepared three complete EN/FA project pairs in the existing seed schema and a human-readable review document; original seed sources were preserved.
- Prepared targeted corrections for experience dates, manuscript states, pending AI master's registration and a public CV choice. No private master CV, source book, admission screenshot or employer data was published.
- Existing importer was exercised with JSON Schema validation in SQLite `:memory:` only: six typed project drafts, dry-run rollback, exact-locale draft exclusion, owner-edit preservation and existing site-settings preservation passed. See `VALIDATION.json`.
- No API, model, migration or backend/admin runtime behavior changed. Structured sections remain in the seed payload; StoryDocument/case-study relations must be authored through existing CMS interfaces before final publication.

## Separate PUBLIC repair

Under the existing `PU-14-research` review scope, the shared selected-publications renderer now uses scholarly `date`, the existing academic-stage label helper and the source `venue`, rather than treating CMS publication time as an academic publication year. Base `dc254cd`; worktree `D:/Project/.atlas-worktrees/public-site-integrate`. Its own handoff records verification. Existing queue/dependency acceptance is unchanged.

## Remaining gates

- Final owner review of new wording/translations. The owner explicitly selected the existing desktop CV, including phone and original wording; that publication authorisation is recorded and must not be requested again.
- Persistent authenticated CMS updates and private previews; not performed against production.
- SMTP configuration and actual mailbox delivery; not verified and no message sent.
- SSH: fresh BatchMode attempt on 2026-10-23 timed out during banner exchange, before authentication. No production mutation or release claim.
- The public repair and full content pages require local visual review and owner acceptance. Build and test results do not sign those gates.
- Canonical acceptance reconciliation was already stale. Existing packet states were not promoted or rebaselined.

No commit, push, merge or deploy was performed. The unrelated untracked smoke script in the original PUBLIC checkout was preserved.

## Owner extension: website master CV, 2026-10-23

- Owner authorised the exact desktop `Taha_Mohammadi_ADaMS_CV.pdf` for public download, including its phone number. Hash remains `1506062233a57d21abb9a93d85fdf84b70560a101820a8f47a251e565f951dc4`; no modification or upload occurred.
- Owner also requested the site's master CV to include current projects. New EN/FA public-site master versions were generated from `WEBSITE-MASTER-CV.fa-en.json`, five pages each, containing 12 project/system entries, corrected employment dates, unpublished-manuscript states and pending AI master's registration. Original private masters remain unchanged.
- Output asset paths, page counts, links and hashes are recorded in `CV-RELEASE.json`. All ten output pages were rendered with Poppler and visually reviewed for shaping, RTL order, clipping and overlap; page/text/link self-checks passed.
- Existing live `/admin/` was opened in Chrome to look for a usable session. It rendered a blank application shell with no login/content controls; no upload/mutation was possible. Combined with the SSH banner timeout, production publication remains NOT DONE. No credential or secret was requested or exposed.
- Final PUBLIC browser checks: 24 locale/theme/width combinations passed, no horizontal overflow, minimum new metadata contrast 5.26:1, EN/FA no-JS reading and theme/detail-link interactions passed. Local analytics requests still return 502 through the absent local API proxy; analytics delivery and production behavior are not verified.
- Canonical plan validator completed structural/link checks for 84 tasks and 118 local links, while reporting the pre-existing acceptance state STALE: 18 defects across 10 packets, 44 accepted files drifted. The original reconciliation artifact was preserved; a fresh diagnostic was written outside the repository. No acceptance gate was promoted.
