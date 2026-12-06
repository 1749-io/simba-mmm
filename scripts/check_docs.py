#!/usr/bin/env python3
"""Deterministic documentation hygiene checks for 1749-io/simba-mmm.

Checks:
1. UTF-8 encoding without BOM on Markdown, YAML, and script files.
2. Internal relative Markdown links resolve to existing files or directories.
3. Active docs do not reintroduce retired product claims, old repo slugs, or
   contradicted feature counts.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

SKIP_DIRS = {".git", "_site", "node_modules", ".venv"}
BOM_CHECK_EXTS = {".md", ".yml", ".yaml", ".py"}

# Retired or contradicted claims that have previously caused drift in simba-mmm.
BANNED_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (
        re.compile(r"\bAI Data Auditor\b"),
        "Use 'Data Validator' (not 'AI Data Auditor').",
    ),
    (
        re.compile(r"\b10 (?:specialized |automated )?checks\b", re.IGNORECASE),
        "Data Validator has 8 modules and 34 checks (not 10).",
    ),
    (
        re.compile(r"\b10 validation categories\b", re.IGNORECASE),
        "Data Validator has 8 modules and 34 checks (not 10 categories).",
    ),
    (
        re.compile(r"R-hat\s*>\s*1\.1\b"),
        "R-hat > 1.1 is not a shipped threshold; the legacy convergence screen is > 1.2 (values below 1.05 are ideal).",
    ),
    (
        re.compile(r"\bManaged tier\b", re.IGNORECASE),
        "Plan name is Enterprise / Managed Services, not 'Managed tier'.",
    ),
    (
        re.compile(r"\bnialloulton/[A-Za-z0-9_.-]+", re.IGNORECASE),
        "Use '1749-io/*' organization repository links rather than personal 'nialloulton/*' slugs.",
    ),
    (
        re.compile(r"\bgetsimba-ai/[A-Za-z0-9_.-]+", re.IGNORECASE),
        "Use '1749-io/*' organization repository links rather than 'getsimba-ai/*' slugs.",
    ),
    (
        re.compile(r"Settings\s*>\s*Billing"),
        "Plan and usage live under Profile > Subscription (not Settings > Billing).",
    ),
    (
        re.compile(r"\bno approval step\b", re.IGNORECASE),
        "New accounts require team approval; do not claim there is no approval step.",
    ),
    (
        re.compile(r"\bdoes(?:n't| not) design (?:or run )?tests\b", re.IGNORECASE),
        "Simba can design a time holdout or geo split from a saved model; it does not run or analyze tests.",
    ),
    (
        re.compile(r"\b50\s*MB\b", re.IGNORECASE),
        "Modeling-dataset CSV upload limit is 10 MB (not 50 MB).",
    ),
    (
        re.compile(r"\bdeleted after 90 days\b", re.IGNORECASE),
        "Account data is not auto-deleted after 90 days when a trial expires.",
    ),
    (
        re.compile(r"~?3,000\s+samples\b", re.IGNORECASE),
        "Default MCMC posterior draws are 1,000 draws x 2 chains (2,000 samples, not ~3,000).",
    ),
]

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"^\s*(```|~~~)")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "tel:", "data:", "#")


def iter_files(exts: set[str]) -> list[Path]:
    files: list[Path] = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if path.suffix.lower() in exts:
            files.append(path)
    return files


def strip_fenced_code(lines: list[str]) -> list[tuple[int, str]]:
    visible: list[tuple[int, str]] = []
    in_fence = False
    for idx, line in enumerate(lines, start=1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            visible.append((idx, line))
    return visible


def check_bom(files: list[Path]) -> list[str]:
    errors: list[str] = []
    for path in files:
        raw = path.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf"):
            rel = path.relative_to(ROOT).as_posix()
            errors.append(f"BOM: {rel} starts with a UTF-8 BOM; save as plain UTF-8.")
    return errors


def check_relative_links(md_files: list[Path]) -> list[str]:
    errors: list[str] = []
    for path in md_files:
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        for lineno, line in strip_fenced_code(text.splitlines()):
            # Strip inline code spans so example markdown syntax is ignored.
            cleaned = re.sub(r"`[^`]*`", "", line)
            for match in LINK_RE.finditer(cleaned):
                raw_target = match.group(1).strip()
                if not raw_target or raw_target.startswith(EXTERNAL_PREFIXES):
                    continue
                if "{{" in raw_target or "{%" in raw_target:
                    continue
                target_no_anchor = raw_target.split("#", 1)[0].split("?", 1)[0]
                if not target_no_anchor:
                    continue
                decoded = unquote(target_no_anchor)
                if decoded.startswith("/"):
                    candidate = (ROOT / decoded.lstrip("/")).resolve()
                else:
                    candidate = (path.parent / decoded).resolve()
                if not candidate.is_relative_to(ROOT.resolve()):
                    errors.append(f"LINK: {rel}:{lineno} escapes repo root -> {raw_target}")
                    continue
                if candidate.exists():
                    continue
                # GitHub Pages / Jekyll clean URLs may link to a folder or .md without extension.
                if (
                    candidate.with_suffix(".md").is_file()
                    or (candidate / "README.md").is_file()
                    or (candidate / "index.md").is_file()
                ):
                    continue
                errors.append(f"LINK: {rel}:{lineno} broken relative target -> {raw_target}")
    return errors


def check_banned_claims(md_files: list[Path]) -> list[str]:
    errors: list[str] = []
    for path in md_files:
        rel = path.relative_to(ROOT).as_posix()
        # Exclude standalone educational notebooks from platform-UI claim checks.
        if rel.startswith("notebooks/"):
            continue
        text = path.read_text(encoding="utf-8")
        for lineno, line in enumerate(text.splitlines(), start=1):
            for pattern, reason in BANNED_PATTERNS:
                if pattern.search(line):
                    errors.append(f"CLAIM: {rel}:{lineno} matches {pattern.pattern!r} ({reason})")
    return errors


def main() -> int:
    bom_files = iter_files(BOM_CHECK_EXTS)
    md_files = [p for p in bom_files if p.suffix.lower() == ".md"]

    errors: list[str] = []
    errors.extend(check_bom(bom_files))
    errors.extend(check_relative_links(md_files))
    errors.extend(check_banned_claims(md_files))

    if errors:
        print(f"Documentation check failed with {len(errors)} issue(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"Documentation check passed ({len(md_files)} Markdown files, "
        f"{len(bom_files)} total checked files)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
