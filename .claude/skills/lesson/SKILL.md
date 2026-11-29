---
name: lesson
description: Write a bilingual (fa/en) Learning chapter or lesson as an LMD Bundle v2 from a textbook source, check it locally, and hand the owner the upload step. Use when the owner types /lesson <course-slug> <chapter-slug> [source path].
---

# /lesson — write a chapter bundle

Contract: `Docs/03-contracts/LMD-BUNDLE-V2.md`. Lesson shape:
`Docs/01-product/learning-2026-11/LEARNING-V2-PROPOSAL.fa.md` §3 and the rules in
`Docs/01-product/learning-2026-11/LMD-PROMPT-V2.fa.md` (same rules as the ChatGPT prompt).
A complete example chapter: `Docs/03-contracts/fixtures/lmd-bundle-v2/valid-full.txt`.

Follow these steps in order.

1. **Input.** `/lesson <course-slug> <chapter-slug> [source path]`. Without a path, read
   `Content-Inbox/<course>/<chapter>/`. Ask only if neither exists.
2. **Read the source.** Word with `pandoc` when installed, PDF, or images directly. Keep
   section and page numbers for `source_ref`.
3. **Show the chapter map and wait for the owner's OK.** One table: lesson slug, fa title,
   en title, section and pages, concepts, requires, suggested widget (`vectors` or `lines`
   only — the site renders no others yet), number of quizzes. Write nothing before the OK.
4. **Write the bundle** to `Content-Inbox/<course>/<chapter>/out/<chapter>.bundle.txt`,
   Persian first, English with translatable fence fields only.
5. **Check it:** `cd Back-End; uv run python manage.py lmd_bundle_check <path> --json`.
   Fix every error and run again until there are none. Fix warnings where you can; list
   the rest with a reason.
6. **Copyright** (Learning plan §3.8): never copy the book's text, change every example's
   numbers, cite section and page.
7. **Report:** file path, lesson count, remaining warnings, and a list of "places I am not
   sure about" (solutions, answers, terms).
8. **Upload step for the owner** (they run it: it needs their password and OTP). Write a
   `plan.json` next to the bundle with two operations — `POST
   /learning/courses/<id>/import/preview`, then `POST .../import/commit` with body
   `{"text": <bundle>, "acceptWarnings": true}` — and give the command:
   `cd Back-End; uv run python scripts/cms_bridge.py --plan <plan.json> --apply --interactive`.
   Get the course id from the owner or from `/content/course` through the bridge; never
   guess it. The owner can also paste the bundle into the course editor's "Import chapter".
9. **Never publish.** Imports are drafts; the owner reviews and publishes in the admin
   ("Publish both languages").
