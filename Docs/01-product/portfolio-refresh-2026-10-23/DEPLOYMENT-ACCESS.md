# Publication access — 2026-10-23 continuation

Owner explicitly authorised completing the website update and an SSH-free agent management channel if needed. The prior desktop-CV/phone authorisation remains valid. No repeated publication-permission request is required.

Existing HTTPS CMS APIs provide the channel; the new local CLI is described in `Back-End/docs/operations/AGENT-CMS-BRIDGE.md` (from workspace root). It requires the owner's existing authenticated MFA account; no replacement credentials or access grants were created.

Prepared operations:

- `CMS-CREATE-DRAFTS.plan.json`: six bilingual project draft creates, derived from the source-backed content records. Resolve current live IDs/slug matches before executing. This does not author StoryDocument/typed case-study relations or publish the pages.
- `CMS-UPLOAD-CVS.plan.json`: exact owner-approved original desktop PDF plus the two new website master PDFs, pinned to their release SHA-256 values. Returned live media IDs must be used in a separate settings/download update.

Both plans default to review only; no upload or content mutation has occurred. Browser sign-in and CLI sign-in use separate sessions. Do not extract browser cookies to bridge them.

## Evidence

- `/health/` returns 200 and reports DB/contact service health; this does not prove actual email delivery.
- `/api/v1/admin/auth/me`, `/content/schema`, `/publication-jobs` return 401 anonymously, preserving the authorization boundary.
- Deployed bundle identifies `/admin/sign-in`, not `/admin/login`, as its sign-in route.
- Fresh in-app browser capture at the correct `/admin/sign-in`: HTML 200; main `index-BmiTuoT1.js` and `index-DOvMkWXm.css` both fail with `net::ERR_CONNECTION_CLOSED`. The root remains empty. This is a resource-loading failure, not evidence of bad credentials. Independent Python HTTPS retrieval of the same assets succeeds; the proxy/transport/edge cause is unresolved.
- Owner also reports both earlier suggested login paths fail, with screenshots showing an initially visible staff form followed by a closed connection. No successful user login was observed.
- Fresh SSH retry at the recorded host timed out during banner exchange. No stale staging deploy was executed.

## Remaining live steps

1. Obtain a valid existing CMS MFA login through the working HTTPS CLI or restore usable browser resource delivery. Do not send passwords or OTPs in chat.
2. Read current records/schema/settings, save recoverable revisions and reconcile owner edits before preparing updates with actual IDs/If-Match.
3. Upload approved PDFs, configure existing downloads, author complete bilingual draft stories/case studies and targeted factual corrections, then publish under the owner's existing authorisation.
4. Verify configured publication-job/runner behavior. If missing, use the host provider's authenticated console to activate it once; no currently valid host-provider URL/access was supplied or inferred.
5. Verify actual public content and download hashes. No claim that the public site is updated until this passes.
