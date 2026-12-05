# Architecture Decisions

<!-- PRODUCT-V2.1 -->
Current unified execution: [ADR-0010](ADR-0010-UNIFIED-EXECUTION-CONTRACTS.md). It reconciles the V2 visual plan and expanded product scope without modifying accepted historical decisions.
<!-- /PRODUCT-V2.1 -->

Accepted decisions are immutable records.
Supersede an old decision with a new numbered decision.

Current product-extension decision: [ADR-0009](ADR-0009-RESEARCH-FIRST-CONTENT-COMPLETE-PRODUCT.md) — research-first identity, independent detail pages and CMS coverage. Runtime and interface acceptance remain open.

Current Home hero decision: [ADR-0011](ADR-0011-HOME-HERO-V3.md) — copy column plus a live constellation drawn from the published graph; supersedes the Home part of ADR-0008 and the Hero v2 scroll sequence.

Current admin authentication decision: [ADR-0013](ADR-0013-ADMIN-SECOND-FACTOR-DISABLED.md) — the TOTP second factor is no longer enforced on any surface; enrollment, the device tables and the wire fields are kept so it can be restored. CSRF, the staff check, the ADR-0012 member-session boundary, rate limiting and audit are unchanged.

Current visual-recovery decision: [ADR-0008](ADR-0008-HOME-GRAPH-HERO-AND-PROCEDURAL-MOTION.md) — Home graph inside the hero, gateway-only portal, bounded GSAP/Three.js. This partially supersedes ADR-0007 and the older public motion/recovery constraints without implying runtime or visual acceptance.

Initial decisions:

- [ADR-0001](ADR-0001-THREE-INDEPENDENT-REPOSITORIES.md): Three independent product repositories
- [ADR-0002](ADR-0002-STATIC-FIRST-ASTRO-PUBLIC-SITE.md): Static-first Astro public site
- [ADR-0003](ADR-0003-REACT-VITE-ADMIN-SPA.md): React/Vite admin SPA
- [ADR-0004](ADR-0004-MIGRATED-DJANGO-NINJA-BACKEND.md): Migrated Django/Ninja backend
- [ADR-0005](ADR-0005-CENTRAL-CONTRACTS-LOCAL-IMPLEMENTATION-DOCS.md): Central coordination documents with repository-local implementation documents
