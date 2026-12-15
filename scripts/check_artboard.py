#!/usr/bin/env python3
"""Verify that the artboard stays living documentation.

Four independent checks, all read-only:

1. Section coverage: every slug the registry publishes has exactly one
   `<section class="component-section" id="<slug>">` in design/system.html, and
   no section documents a slug the registry does not publish.
2. Section shape: each of those sections carries a title, a one-line
   description, a light sample, a dark sample and the list of tokens it
   consumes.
3. Self-contained file: no element attribute pointing at http://, https:// or
   //, no remote `url()` or `@import` in the styles, and every tag closed in
   order.
4. Eyebrow order: the eyebrows numbered `NN · ...` ascend from 01 in document
   order, with no repeat and no gap. An eyebrow without a number is skipped.

Published slugs come from the registry sources on disk: `registry/ui/<slug>.tsx`,
`registry/blocks/<slug>/`, and the `items` of `registry.json` once V01-24
creates it. At V01-04 no component is published yet, so the coverage check is
green over an empty set and starts biting with the first component issue.

Exit code 0 only when all four pass. Run: python3 scripts/check_artboard.py
"""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTBOARD = ROOT / "design" / "system.html"
REGISTRY = ROOT / "registry"

VOID = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}
REMOTE_URL = re.compile(r"^\s*(?:https?:)?//", re.IGNORECASE)
# Remote CSS: `url(...)` and `@import`, with or without a scheme.
CSS_URL = re.compile(
    r"(?:@import\s+(?:url\()?\s*['\"]?\s*(?:https?:)?//|url\(\s*['\"]?\s*(?:https?:)?//)",
    re.IGNORECASE,
)
# Attributes that legitimately hold a URI: an XML namespace is an identifier, not
# a resource the page loads.
NAMESPACE_ATTRIBUTES = {"xmlns"}
TOKEN_NAME = re.compile(r"^--[a-z0-9][a-z0-9-]*$")
# A numbered eyebrow reads "07 · Campos".
EYEBROW_NUMBER = re.compile(r"^\s*(\d+)\s*·")

checks = 0
failures: list[str] = []


def ok(message: str) -> None:
    global checks
    checks += 1
    print(f"  ok   {message}")


def bad(message: str) -> None:
    global checks
    checks += 1
    failures.append(message)
    print(f"  FAIL {message}")


class ArtboardParser(HTMLParser):
    """Collect component sections and tag-balance problems in one pass."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, int]] = []
        self.unbalanced: list[str] = []
        self.sections: list[dict] = []
        self.external: list[str] = []
        self.eyebrows: list[dict] = []
        self._section: dict | None = None
        self._capture: str | None = None
        self._capture_tag: str | None = None
        self._capture_line = 0
        self._buffer: list[str] = []

    # -- tags ------------------------------------------------------------
    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = {name: (value or "") for name, value in attrs}
        self._note_external(tag, attributes)

        if tag in VOID:
            return

        self.stack.append((tag, self.getpos()[0]))

        classes = attributes.get("class", "").split()
        if "eyebrow" in classes:
            self._capture = "eyebrow"
            self._capture_tag = tag
            self._capture_line = self.getpos()[0]
            self._buffer = []
            return

        if tag == "section" and "component-section" in classes:
            if self._section is not None:
                self.unbalanced.append(
                    f"line {self.getpos()[0]}: a component-section opens inside another one"
                )
            self._section = {
                "id": attributes.get("id", "").strip(),
                "line": self.getpos()[0],
                "depth": len(self.stack),
                "title": False,
                "description": "",
                "light": False,
                "dark": False,
                "token_list": False,
                "tokens": [],
            }
            return

        section = self._section
        if section is None:
            return

        if tag in {"h2", "h3"}:
            section["title"] = True
        if "component-section-desc" in classes:
            self._capture = "description"
            self._buffer = []
        if attributes.get("data-theme") in {"light", "dark"}:
            section[attributes["data-theme"]] = True
        if tag == "ul" and "component-tokens" in classes:
            section["token_list"] = True
        if tag == "li" and section["token_list"]:
            self._capture = "token"
            self._buffer = []

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._note_external(tag, {name: (value or "") for name, value in attrs})

    def handle_endtag(self, tag: str) -> None:
        if tag in VOID:
            self.unbalanced.append(f"line {self.getpos()[0]}: </{tag}> closes a void element")
            return

        line = self.getpos()[0]
        if self._capture == "eyebrow" and tag == self._capture_tag:
            self.eyebrows.append(
                {"line": self._capture_line, "text": "".join(self._buffer).strip()}
            )
            self._capture = None
            self._capture_tag = None
        if self._capture == "description" and tag == "p":
            if self._section is not None:
                self._section["description"] = " ".join("".join(self._buffer).split())
            self._capture = None
        if self._capture == "token" and tag == "li":
            if self._section is not None:
                self._section["tokens"].append("".join(self._buffer).strip())
            self._capture = None

        if not self.stack:
            self.unbalanced.append(f"line {line}: </{tag}> closes nothing")
            return

        if self.stack[-1][0] != tag:
            open_tags = [name for name, _ in self.stack]
            if tag not in open_tags:
                self.unbalanced.append(f"line {line}: </{tag}> has no opening tag")
                return
            while self.stack and self.stack[-1][0] != tag:
                name, opened = self.stack.pop()
                self.unbalanced.append(
                    f"line {line}: </{tag}> arrives with <{name}> from line {opened} still open"
                )
            self.stack.pop()
        else:
            self.stack.pop()

        section = self._section
        if tag == "section" and section is not None and len(self.stack) < section["depth"]:
            self.sections.append(section)
            self._section = None
            self._capture = None

    def handle_data(self, data: str) -> None:
        if self._capture is not None:
            self._buffer.append(data)

    # -- helpers ---------------------------------------------------------
    def _note_external(self, tag: str, attributes: dict[str, str]) -> None:
        for name, value in attributes.items():
            if name.startswith("xmlns") or name in NAMESPACE_ATTRIBUTES:
                continue
            if REMOTE_URL.match(value):
                self.external.append(f"line {self.getpos()[0]}: <{tag} {name}=\"{value}\">")


def published_slugs() -> list[str]:
    """Slugs the registry publishes, read from the sources on disk."""
    slugs: set[str] = set()

    ui = REGISTRY / "ui"
    if ui.is_dir():
        slugs.update(path.stem for path in ui.glob("*.tsx"))

    blocks = REGISTRY / "blocks"
    if blocks.is_dir():
        for path in blocks.iterdir():
            if path.is_dir() and any(path.glob("*.tsx")):
                slugs.add(path.name)

    manifest = REGISTRY / "registry.json"
    if manifest.is_file():
        try:
            items = json.loads(manifest.read_text(encoding="utf-8")).get("items", [])
        except (json.JSONDecodeError, AttributeError) as error:
            bad(f"registry.json is not readable: {error}")
            items = []
        for item in items:
            if isinstance(item, dict) and str(item.get("name", "")).strip():
                slugs.add(str(item["name"]).strip())

    return sorted(slugs)


def main() -> int:
    print(f"Artboard: {ARTBOARD.relative_to(ROOT)}")
    if not ARTBOARD.is_file():
        print(f"FAIL {ARTBOARD.relative_to(ROOT)} is missing")
        print("\nRESULT: 1 failure(s) out of 1 checks")
        return 1

    html = ARTBOARD.read_text(encoding="utf-8")
    parser = ArtboardParser()
    parser.feed(html)
    parser.close()

    print("\n1. Section coverage (registry -> artboard)")
    slugs = published_slugs()
    documented = [section["id"] for section in parser.sections if section["id"]]
    print(f"  published slugs: {len(slugs)}" + (f" ({', '.join(slugs)})" if slugs else ""))
    print(f"  component sections: {len(parser.sections)}")

    repeated = sorted({slug for slug in documented if documented.count(slug) > 1})
    if repeated:
        bad(f"duplicate sections for slug(s): {', '.join(repeated)}")
    else:
        ok("every component section carries a distinct id")

    missing = [slug for slug in slugs if slug not in documented]
    if missing:
        bad(f"published slug(s) with no section: {', '.join(missing)}")
    else:
        ok("every published slug has its section")

    orphan = [slug for slug in documented if slug not in slugs]
    if orphan:
        bad(f"section(s) documenting unpublished slug(s): {', '.join(orphan)}")
    else:
        ok("no section documents a slug the registry does not publish")

    zero = [section for section in parser.sections if not section["id"]]
    if zero:
        lines = ", ".join(str(section["line"]) for section in zero)
        bad(f"component section(s) with no id at line(s) {lines}")
    else:
        ok("every component section has an id")

    print("\n2. Section shape")
    if not parser.sections:
        ok("no component section to check yet")
    for section in parser.sections:
        where = f"#{section['id'] or 'sin id'} (line {section['line']})"
        if section["title"]:
            ok(f"{where}: has a title")
        else:
            bad(f"{where}: has no h2 or h3 title")

        if section["description"]:
            ok(f"{where}: has a description with text")
        else:
            bad(f"{where}: has no p.component-section-desc with text")

        for theme in ("light", "dark"):
            if section[theme]:
                ok(f"{where}: has a {theme} sample")
            else:
                bad(f"{where}: has no [data-theme=\"{theme}\"] sample")

        invalid = [token for token in section["tokens"] if not TOKEN_NAME.match(token)]
        if not section["token_list"]:
            bad(f"{where}: has no ul.component-tokens token list")
        elif not section["tokens"]:
            bad(f"{where}: its ul.component-tokens lists no <li><code>--token</code>")
        elif invalid:
            bad(f"{where}: token list has entries that are not token names: {', '.join(invalid)}")
        else:
            ok(f"{where}: lists {len(section['tokens'])} token(s)")

    print("\n3. Self-contained file")
    if parser.external:
        bad(f"{len(parser.external)} external resource(s): {'; '.join(parser.external)}")
    else:
        ok("no attribute of any element points outside the file")

    remote_css = CSS_URL.findall(html)
    if remote_css:
        bad(f"{len(remote_css)} remote url() or @import in the styles")
    else:
        ok("no remote url() or @import in the styles")

    if parser.unbalanced:
        for problem in parser.unbalanced:
            bad(f"unbalanced tag: {problem}")
    elif parser.stack:
        lines = ", ".join(f"<{name}> line {line}" for name, line in parser.stack)
        bad(f"{len(parser.stack)} tag(s) left open: {lines}")
    else:
        ok("every tag closes in order")

    print("\n4. Eyebrow numbering")
    numbered = []
    for eyebrow in parser.eyebrows:
        match = EYEBROW_NUMBER.match(eyebrow["text"])
        if match is not None:
            numbered.append((int(match.group(1)), eyebrow["line"]))
    if not numbered:
        ok("no numbered eyebrow to order yet")
    elif [number for number, _ in numbered] == list(range(1, len(numbered) + 1)):
        ok(f"{len(numbered)} numbered eyebrow(s) ascend 01..{len(numbered):02d} with no repeat or gap")
    else:
        where = ", ".join(f"{number:02d} at line {line}" for number, line in numbered)
        bad(f"eyebrow numbers do not ascend from 01 without repeats or gaps: {where}")

    print()
    if failures:
        print(f"RESULT: {len(failures)} failure(s) out of {checks} checks")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print(f"RESULT: all {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
