# AI Resources Adoption Guide (`D:\Project\ai resources` Audit)

Date: `2026-12-20`
Source catalog: `D:\Project\ai resources\AI_Resources_Agent_Ready_FA.json` (266 resources), `PORTFOLIO_MAP_FA.md`, `TOP10_TESTS_FA.md`, and `README-Taha-FA.md`.
Hardware baseline: RTX 3050 (~6 GB VRAM), 40 GB RAM, Windows workstation.

> **Guiding rule:** Do not bloat global environments or runtime bundles. Install Python tools inside each project's `.venv` (`uv pip install ...`), run one-off Node CLIs via `npx`, and keep `Front-End/public-site` under its 15 KB gzipped JS budget with full no-JS readability.

## 1. Already Installed & Verified on Host (No Reinstall Needed)

### CLI & Runtime Tools
| Catalog ID | Tool | Status / Role |
| --- | --- | --- |
| R009 | Codex CLI (`0.163.0`) | Coding and review (use `-m gpt-6-astra` when default returns 400) |
| R210 | OpenCode (`1.18.31`) | Independent coding harness |
| R212 | Claude Code | Primary coding harness |
| R229 | Ollama (`0.40.10`, port `11450`) | Local models API at `http://127.0.0.1:11450` |
| R251 | Semgrep | Static security analysis before releases |
| R190 | llmfit | Hardware compatibility check before pulling new models |
| R242 | Playwright (`1.64.1` Python) | UI, RTL, responsive, and visual regression tests |
| R252 | pytest (`9.0.3`) | Python tests (prefer project `.venv` when running suites) |
| R077 | FFmpeg (`9.0`) | Audio/video conversion for course/speech experiments |
| — | `uv`, `node`/`npm`/`npx`, `docker`, `git`, `rg` | Core tooling |

### Local Ollama Models
- `bge-m3:latest` (1.2 GB — catalog **R261**) — bilingual retrieval baseline
- `qwen3-embedding:latest` (4.7 GB) — bilingual embeddings comparison
- `glm-ocr:latest` (2.7 GB) & `PaddleOCR-VL-1.6-GGUF` (1.8 GB) — OCR for scans, tables, formulas
- `qwen3.5:4b` / `qwen3.5:9b`, `eam-small` / `eam-big` — local general and domain models

### Already-Installed Skills (`~/.agents/skills/`) Overlapping the Catalog
- `web-design-guidelines` ≈ **R041** (Web Interface Guidelines)
- `frontend-design`, `design-system`, `tailwind-v4-shadcn` ≈ **R037 / R038 / R031**
- `webapp-testing` ≈ **R242** (Playwright)
- `codebase-memory` (+ `codebase-memory-mcp`) ≈ **R253** (code graph / Tree-sitter)
- `diagram-design`, `postgresql-table-design`, `hf-cli`, `django-*`, `astro`, `vercel-*`, `humanized-academic-writing`, `ai-native-sdlc`

## 2. Used Directly in `tahamohammadi-platform`

| Resource | How It Is Applied |
| --- | --- |
| **R041 (`web-design-guidelines`)** | Keyboard focus, accessible names, theme contrast (`#097b69` light / `#4fd1b5` dark), and consistent RTL/LTR symmetry across Waves A–C. |
| **R053 (`BidiLens` principles)** | Isolate mixed Latin/Persian identifiers, dates, and code tokens without mutating source copy; eliminate `text-align: justify` on headings/cards. |
| **Emil Kowalski Skills / Impeccable / Make Interfaces Feel Better** | Design & CSS motion craft references only (subtle lift, scroll-linked CSS variable spine, `prefers-reduced-motion`). No heavy runtime animation libraries (GSAP/Lottie/Two.js) are added to `public-site`. |
| **R251 (`Semgrep`) & R242 (`Playwright`)** | Pre-release static checks and responsive/RTL visual checks. |
| **R182 (`Shekar`)** | Recommended optional `.venv` addition for `Back-End` / `PARS-SQL` search normalization (`ي/ی`, `ك/ک`, ZWNJ) on search indexes only. |

## 3. On-Demand Per-Project Installs (Do Not Install Globally)

Run inside the target repository root when the specific workflow starts:

```powershell
# Reproducible prompt & SQL evals (PARS-SQL, benchmark-AI, course exercises)
npx promptfoo@latest init

# Persian search normalization (in Back-End / PARS-SQL .venv)
uv pip install shekar

# Speech-to-text (in Speech_To_Text .venv)
uv pip install faster-whisper

# Structured tool outputs & local model gateway (workbench / EAM assistant)
uv pip install pydantic-ai
uv pip install litellm

# Multi-step agent/SQL evals (benchmark-AI .venv)
uv pip install inspect-ai

# Math explainer clips (isolated venv for courses)
uv pip install manim

# Hardware check before pulling any new local model
llmfit
```

## 4. Archived / Deferred on Current Hardware

- **Heavy local video/3D/world models** (`Wan2.1`, `HunyuanVideo`, `CARLA`, `Genesis World`): exceed 6 GB VRAM baseline.
- **Server inference engines** (`vLLM`, `SGLang`): suited for multi-GPU Linux servers; Ollama covers local Windows testing.
- **Premature multi-agent/memory/vector layers** (`CrewAI`, `AutoGen`, `Mem0`, `Qdrant`, `pgvector`): defer until a concrete retrieval or workflow benchmark against `bge-m3:latest` / `qwen3-embedding` proves the extra operational cost pays off.
