# Content-Inbox

Local drop folder for lesson sources (Learning v2 plan C1-02). Only this README is
tracked; everything else here is ignored by git.

Layout: `Content-Inbox/<course-slug>/<chapter-slug>/` holds the source (Word, PDF or
images). `/lesson <course> <chapter>` in Claude Code writes the bundle to
`Content-Inbox/<course>/<chapter>/out/<chapter>.bundle.txt` and a `plan.json` for the
upload.

Check a bundle by hand: `cd Back-End; uv run python manage.py lmd_bundle_check <file> --json`.
