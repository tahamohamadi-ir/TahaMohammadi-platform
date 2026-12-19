# Knowledge Atlas Expansion Plan (4 → 11 Connected Nodes)

## Current State
`GET /api/atlas/{en,fa}` currently publishes **4 nodes and 3 relations** (Identity + 3 research topics).

## Target Graph (11 Nodes, 14 Relations)

### Core Identity (1 node)
- `identity-taha` — Taha Mohammadi (`brand`)

### Research Pillars (3 nodes)
- `pillar-nlp-sql` — Trustworthy Persian NLP & Data Access (`research`)
- `pillar-human-ai-viz` — Human-Centered AI & Visual Analytics (`signature`)
- `pillar-signals-embodied` — Multimodal Signals & Embodied Systems (`context`)

### Flagship Artifacts (7 nodes)
- `proj-pars-sql` → `pars-sql-vtd-edge`
- `proj-persian-sql-dataset` → `persian-text-to-sql-dataset`
- `proj-hc20dt` → `hc20dt-pipe-inspection`
- `proj-wearlab` → `wearlab-watch8`
- `proj-eeg-bci` → `eeg-bci-social-attention`
- `book-dashboards` → `design-engineering-analytical-dashboards`
- `edu-open-courses` → `/education/`

### Relations (14 directed edges)
- `identity-taha` → `pillar-nlp-sql`, `pillar-human-ai-viz`, `pillar-signals-embodied` (`research-focus`)
- `pillar-nlp-sql` → `proj-pars-sql`, `proj-persian-sql-dataset`, `edu-open-courses` (`evidenced-by`)
- `pillar-human-ai-viz` → `book-dashboards`, `proj-pars-sql`, `edu-open-courses` (`evidenced-by`)
- `pillar-signals-embodied` → `proj-hc20dt`, `proj-wearlab`, `proj-eeg-bci` (`evidenced-by`)
- `proj-persian-sql-dataset` → `proj-pars-sql` (`supports`)
- `proj-wearlab` → `proj-eeg-bci` (`informs`)

> Publish Wave 1B project and book records first so every Atlas node links strictly to a real, published slug in both `fa` and `en`.
