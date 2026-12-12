#!/usr/bin/env python3
"""Build the publication manifest from docs/backlog/backlog.md.

The manifest is the only input publish_issues.py accepts. It is generated, never
hand-edited: the backlog document stays the source of truth and the manifest is a
projection of it, so a divergence is a regeneration, not a patch.

Usage:
    python3 scripts/build_manifest.py [--out docs/backlog/manifest.json]

The approval block is deliberately absent. A human grants publication over the
digest this script produces, and publish_issues.py refuses anything else.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BACKLOG = REPO_ROOT / "docs" / "backlog" / "backlog.md"
REPOSITORY = "borjalofe/valencia-toastmasters-design-system"
SCHEMA_VERSION = 1

# v0.1 issues carry a full body under "#### V01-01 — Title" until the next heading.
FULL_ISSUE = re.compile(r"^#### (V\d\d-\d\d) — (.+)$")
# Every later issue is one table row: | V02-01 | [UPDATE] Title | Scope |
ROW_ISSUE = re.compile(r"^\| (V\d\d-\d\d) \| (.+?) \| (.+?) \|")
HEADING = re.compile(r"^#{1,4} ")
UPDATE_PREFIX = " [UPDATE]"  # not used; kept out of the way


def strip_update(title: str) -> str:
    title = title.strip()
    return title[len("[UPDATE]") :].strip() if title.startswith("[UPDATE]") else title


def parse_full_issues(lines: list[str]) -> dict[str, dict]:
    found: dict[str, dict] = {}
    index = 0
    while index < len(lines):
        match = FULL_ISSUE.match(lines[index])
        if not match:
            index += 1
            continue
        key, title = match.group(1), match.group(2)
        body: list[str] = []
        index += 1
        while index < len(lines) and not HEADING.match(lines[index]):
            body.append(lines[index])
            index += 1
        found[key] = {"title": strip_update(title), "body": "\n".join(body).strip()}
    return found


def parse_row_issues(lines: list[str]) -> dict[str, dict]:
    found: dict[str, dict] = {}
    for line in lines:
        match = ROW_ISSUE.match(line)
        if not match:
            continue
        key, title, scope = match.group(1), match.group(2), match.group(3)
        if key.startswith("V01-"):
            # v0.1 is written with full bodies; a table row here would be a duplicate.
            continue
        found.setdefault(key, {"title": strip_update(title), "scope": scope.strip()})
    return found


def row_body(entry: dict) -> str:
    return (
        f"Alcance: {entry['scope']}\n\n"
        "El cuerpo completo de este issue se escribe cuando se planifica su versión, "
        "siguiendo la estructura de los issues de v0.1: alcance, exclusiones, aceptación "
        "observable, evidencia esperada, documentación y validación."
    )


def build() -> dict:
    lines = BACKLOG.read_text(encoding="utf-8").split("\n")
    full = parse_full_issues(lines)
    rows = parse_row_issues(lines)

    objects: list[dict] = []
    for key in sorted(set(full) | set(rows)):
        version = int(key[1:3])
        if key in full:
            entry = full[key]
            body = entry["body"]
            if not body:
                raise SystemExit(f"{key}: full issue has an empty body")
            title = entry["title"]
        else:
            entry = rows[key]
            body = row_body(entry)
            title = entry["title"]
        objects.append(
            {
                "key": key,
                "title": title,
                "body": body,
                "labels": [],
                "milestone": version,
            }
        )

    return {
        "schema_version": SCHEMA_VERSION,
        "repository": REPOSITORY,
        "objects": objects,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default=str(REPO_ROOT / "docs" / "backlog" / "manifest.json"))
    args = parser.parse_args()

    manifest = build()
    out = Path(args.out)
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    per_version: dict[int, int] = {}
    for obj in manifest["objects"]:
        per_version[obj["milestone"]] = per_version.get(obj["milestone"], 0) + 1
    counts = ", ".join(f"v0.{version}: {count}" for version, count in sorted(per_version.items()))
    print(f"{len(manifest['objects'])} objects -> {out}")
    print(counts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
