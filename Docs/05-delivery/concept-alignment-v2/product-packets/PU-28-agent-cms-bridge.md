# PU-28-agent-cms-bridge — Existing HTTPS CMS access for agents

Owner: **BACKEND**. Owner instruction: 2026-10-23, publish the prepared refresh and provide an SSH-free management channel if needed. Status: **IMPLEMENTED_UNREVIEWED**.

Depends on: PU-02 (DOC_COMPLETE). Consumes current session/OTP/CSRF, content, media and publication-job APIs; no target-only interface is assumed deployed.

## Design and approaches

Reuse the existing HTTPS admin API through a local standard-library CLI. This is the smallest channel that works with existing deployments. A new remote MCP service or server-side command endpoint would require an initial deployment and additional credentials, and does not resolve missing CMS authentication. A local MCP wrapper can be added later if a client actually requires that protocol.

Credentials come from explicit process environment or an interactive hidden password prompt; cookies remain in memory. Do not extract browser cookies, search credential files, create service accounts, change permissions, disable MFA/CSRF/TLS or store credentials. Restrict the destination to the owner site and requests to content/site/media/publication-job operations. Never follow redirects with authentication. No arbitrary server command execution, delete, user-management, internal runner or signed-rebuild-secret interface.

Mutations require an explicit apply flag. Existing-record writes require the caller's reviewed If-Match timestamp. Validate the entire plan and PDF hashes before the first write; stop on first HTTP error, without automatic mutation retries. Receipts distinguish accepted CMS writes from actual successful public rebuilds. Batches are not remote transactions; retain completed receipts after partial failure.

## Exact BACKEND allowlist

- `scripts/cms_bridge.py` — NEW: doctor, authenticated reads, review/apply JSON plans, PDF multipart upload.
- `tests/test_cms_bridge.py` — NEW: isolated transport/auth/validation regression checks.
- `docs/operations/AGENT-CMS-BRIDGE.md` — NEW: commands, environment contract, limitations and publication procedure.
- `docs/quality/product-v2/PU-28-agent-cms-bridge-HANDOFF.md` — NEW: verification and remaining access gates.

Coordinator-only: update BACKEND `TASK-LIST.md`; register this leaf in execution-tasks.json/EXECUTION.md/MASTER-TASK-LIST.md; append current PROJECT-STATUS evidence; add prepared operations JSON and a deployment-access note inside the existing portfolio refresh package, with its PU-27 allowlist extended accordingly.

## Implementation plan

1. Write transport tests for HTTPS/host/path restrictions, cross-origin redirects, CSRF rotation, explicit write activation, If-Match preservation, PDF hash validation and stop-on-conflict; run and observe missing-feature failure.
2. Implement `Bridge` with urllib/CookieJar and a no-redirect handler. Implement `validate_operation`, `run_plan` and CLI using only Python standard library. No Django runtime changes or migrations.
3. Prepare six explicit draft-create operations from the reviewed source package and three hash-pinned PDF uploads; run plan validation without login or writes.
4. Run focused tests, Ruff, full appropriate backend regression suite, and live anonymous doctor. Authenticate only when the owner provides a usable authorized session/account through an existing login channel.
5. Record actual CMS/runner/public results. Never call local tooling a deployed or published update.

Acceptance: tested local channel with no server code change; source-backed plans validate; live authentication/publication outcomes are stated honestly. Stop: **PU-28-agent-cms-bridge_HANDOFF_READY**.
