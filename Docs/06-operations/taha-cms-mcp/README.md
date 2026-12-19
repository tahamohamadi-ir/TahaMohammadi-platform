# Universal `taha-cms` MCP Server, CLI & Multi-Harness Plugin

This tooling gives **Antigravity, Claude Code, Codex CLI, OpenCode, ChatGPT/MCP clients, and terminal scripts** safe, audited, scoped access to the `tahamohamadi.ir` CMS without opening extra ports or storing passwords.

## 1. Issue a Scoped Admin API Token (Recommended)

Run on the server (or locally against a dev database):

```bash
# Default safe scope: agents can read, edit drafts, and upload media — NOT publish.
uv run python manage.py create_admin_token \
  --email mohammadi_t@icss.ac.ir \
  --name antigravity-local

# Optional: grant publish scope explicitly when desired
uv run python manage.py create_admin_token \
  --email mohammadi_t@icss.ac.ir \
  --name owner-cli \
  --scopes read,draft_write,media_upload,publish \
  --days 90

# Revoke immediately at any time
uv run python manage.py revoke_admin_token --name antigravity-local
```

Set the token in your shell/user environment (never commit it):

```powershell
$env:TAHA_CMS_ORIGIN = "https://tahamohamadi.ir"
$env:TAHA_CMS_TOKEN  = "tm_adm_..."
```

> Legacy fallback: if you haven't deployed the `AdminApiToken` migration yet, the MCP/CLI also supports `TAHA_CMS_USERNAME` + `TAHA_CMS_PASSWORD` (+ optional `TAHA_CMS_OTP`) in memory only.

## 2. Terminal CLI (`taha-cms`)

```powershell
cd D:\Project\tahamohammadi-platform\Back-End
uv run python -m tools.taha_cms_mcp.cli doctor
uv run python -m tools.taha_cms_mcp.cli schema
uv run python -m tools.taha_cms_mcp.cli list project --locale fa
uv run python -m tools.taha_cms_mcp.cli page-list --kind page
uv run python -m tools.taha_cms_mcp.cli plan-check ..\Docs\01-product\content-refresh-2026-12\CMS-02-PROJECTS.plan.json
uv run python -m tools.taha_cms_mcp.cli plan-apply ..\Docs\01-product\content-refresh-2026-12\CMS-02-PROJECTS.plan.json --execute
```

## 3. Antigravity Plugin

Already installed at `%USERPROFILE%\.gemini\config\plugins\taha-cms\` (`plugin.json`, `mcp_config.json`, `skills/taha-cms/SKILL.md`). Enable it in **Plugins / Customizations** after setting `TAHA_CMS_TOKEN`.

## 4. Claude Code (`.mcp.json`)

```json
{
  "mcpServers": {
    "taha-cms": {
      "command": "uv",
      "args": ["run", "--directory", "D:/Project/tahamohammadi-platform/Back-End", "python", "-m", "tools.taha_cms_mcp.server"],
      "env": {
        "TAHA_CMS_ORIGIN": "https://tahamohamadi.ir",
        "TAHA_CMS_TOKEN": "${TAHA_CMS_TOKEN}"
      }
    }
  }
}
```

## 5. Codex CLI / OpenCode / Generic MCP Clients

Use the exact same `stdio` command:

- **Command:** `uv`
- **Args:** `["run", "--directory", "D:/Project/tahamohammadi-platform/Back-End", "python", "-m", "tools.taha_cms_mcp.server"]`
- **Env:** `TAHA_CMS_ORIGIN`, `TAHA_CMS_TOKEN`
