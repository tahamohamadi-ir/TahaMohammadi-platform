#!/usr/bin/env python3
"""Check that local documentation links resolve.

The execution-queue validator already checks links inside
`Docs/05-delivery/concept-alignment-v2/`, but that is the scope of the packet
allowlist, not of the documentation set. A link that rots in a tracking or
design document is invisible to it, and a reader following it gets a 404 in the
middle of a decision record.

Excluded by design, and why:
  * `Docs/references/` - historical evidence, not executable instructions.
  * `Docs/superpowers/` and `Docs/templates/` - archived plans and scaffolding.
  * External and anchor-only links - not resolvable from the filesystem.
  * Targets this repository deliberately does not hold: a path inside one of
    the three nested product repositories, or one `.gitignore` excludes (the
    hero-v2 production validation evidence, for instance). Those resolve on a
    full workspace and never in a lone checkout, so calling them broken made
    the gate report five permanent failures that no edit could fix. They are
    counted and named as out-of-repository instead.

Read-only: it reports and exits non-zero, and never rewrites a document.
"""
from __future__ import annotations

import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS = ROOT / "Docs"
SKIP = ("references/", "superpowers/", "templates/")
LINK = re.compile(r"\]\(([^)\s]+)")
REMOTE = ("http:", "https:", "#", "mailto:", "tel:", "data:")
NESTED_REPOS = ("Back-End/", "Front-End/public-site/", "Front-End/admin-panel/")


def outside_repository(targets: list[pathlib.Path]) -> set[pathlib.Path]:
    """The targets this repository is not supposed to hold.

    A path under one of the nested product repositories, or one `.gitignore`
    excludes. `git check-ignore` is the authority for the second: hard-coding
    the patterns here would drift from `.gitignore` silently.
    """
    outside, candidates = set(), []
    for target in targets:
        try:
            rel = target.relative_to(ROOT).as_posix()
        except ValueError:
            outside.add(target)  # escapes the repository entirely
            continue
        if rel.startswith(NESTED_REPOS):
            outside.add(target)
        else:
            candidates.append((rel, target))
    if candidates:
        # `-z` on both sides, and bytes rather than text: with text mode the
        # newline translation on Windows appended a CR to every path, git saw
        # it as part of the name and the answer came back quoted and useless.
        done = subprocess.run(
            ["git", "-C", str(ROOT), "check-ignore", "-z", "--stdin"],
            input=b"\0".join(rel.encode("utf-8") for rel, _ in candidates),
            capture_output=True,
        )
        ignored = {
            chunk.decode("utf-8") for chunk in done.stdout.split(b"\0") if chunk
        }
        outside |= {target for rel, target in candidates if rel in ignored}
    return outside


def main() -> int:
    if not DOCS.is_dir():
        print(f"error: {DOCS} does not exist", file=sys.stderr)
        return 1

    checked = 0
    missing = []
    scanned = 0

    for path in sorted(DOCS.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if any(part in rel for part in SKIP):
            continue
        scanned += 1
        for target in LINK.findall(path.read_text(encoding="utf-8")):
            if target.startswith(REMOTE):
                continue
            checked += 1
            local = target.split("#", 1)[0]
            if not local:
                continue
            resolved = (path.parent / local).resolve()
            if not resolved.exists():
                missing.append((rel, target, resolved))

    outside = outside_repository([resolved for _, _, resolved in missing])
    broken = [(rel, target) for rel, target, r in missing if r not in outside]
    elsewhere = [(rel, target) for rel, target, r in missing if r in outside]

    if elsewhere:
        print(f"Out of repository, not checked ({len(elsewhere)}):")
        for rel, target in elsewhere:
            print(f"  {rel} -> {target}")

    if broken:
        print(f"Broken local documentation links ({len(broken)}):", file=sys.stderr)
        for rel, target in broken:
            print(f"  {rel} -> {target}", file=sys.stderr)
        return 1

    print(
        f"OK: {checked - len(elsewhere)} local links across {scanned} documents "
        f"resolve; {len(elsewhere)} point outside this repository."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
