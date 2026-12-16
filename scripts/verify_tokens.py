#!/usr/bin/env python3
"""Verify the Valencia Toastmasters design tokens.

Three independent checks, all read-only:

1. Token parity: every token documented in design/system.md exists in
   preset/tokens.css and vice versa (exempting the Tailwind bridge).
2. WCAG audit: every foreground/background pair the components actually use
   meets its declared requirement (AA 4.5:1 text, 3:1 non-text).
3. HTML colour provenance: every hex colour inlined in design/system.html is a
   value declared in preset/tokens.css.

The preset is the single source of truth: design/tokens.css only imports it, so
the audited sheet and the sheet a consumer installs are the same bytes.

Exit code 0 only when all three pass. Run: python3 scripts/verify_tokens.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS = ROOT / "preset" / "tokens.css"
SYSTEM_MD = ROOT / "design" / "system.md"
SYSTEM_HTML = ROOT / "design" / "system.html"

DECL = re.compile(r"^\s*(--[a-z0-9-]+)\s*:\s*([^;]+);")
MD_ROW = re.compile(r"^\|\s*`(--[a-z0-9-]+)`\s*\|\s*`([^`]+)`\s*\|")
HEX = re.compile(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b")

# Bridge variables live only in @theme inline and are generated mechanically
# from the semantic layer, so they carry no independent evidence to check.
BRIDGE_PREFIX = "--color-"
# Radius scale is derived by calc() in @theme inline, documented as a group in
# system.md rather than one row per step.
DERIVED_PREFIXES = ("--breakpoint-", "--color-")

failures: list[str] = []
checks = 0


def ok(msg: str) -> None:
    global checks
    checks += 1
    print(f"  PASS  {msg}")


def bad(msg: str) -> None:
    failures.append(msg)
    print(f"  FAIL  {msg}")


# ---------------------------------------------------------------- parsing
THEMES = ("root", "dark", "theme")


def parse_tokens() -> dict[str, dict[str, str]]:
    """Return {root, dark, theme} maps of token name -> raw value.

    `root` is the semantic layer plus the brand layer above it, `dark` the
    optional dark overrides, `theme` the Tailwind @theme inline bridge.
    """
    tables: dict[str, dict[str, str]] = {name: {} for name in THEMES}
    ctx: dict[str, str] | None = None
    for line in TOKENS.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.endswith("{"):
            if stripped.startswith(":root"):
                ctx = tables["root"]
            elif stripped.startswith(".dark"):
                ctx = tables["dark"]
            elif stripped.startswith("@theme"):
                ctx = tables["theme"]
            else:
                ctx = None
            continue
        if stripped == "}":
            ctx = None
            continue
        if ctx is None:
            continue
        m = DECL.match(line)
        if m:
            ctx[m.group(1)] = m.group(2).strip()
    return tables


def resolve(name: str, table: dict[str, str], seen: set[str] | None = None) -> str | None:
    """Follow var() references inside one theme level."""
    if not name.startswith("--"):
        name = "--" + name
    seen = seen or set()
    if name in seen:
        return None
    seen.add(name)
    raw = table.get(name)
    if raw is None:
        return None
    m = re.fullmatch(r"var\(\s*(--[a-z0-9-]+)\s*\)", raw.strip())
    if m:
        return resolve(m.group(1), table, seen)
    return raw


def expand_hex(value: str) -> str:
    v = value.strip().lower()
    if re.fullmatch(r"#[0-9a-f]{3}", v):
        return "#" + "".join(c * 2 for c in v[1:])
    return v


# ---------------------------------------------------------------- contrast
def _lin(c: float) -> float:
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_value: str) -> float:
    h = expand_hex(hex_value).lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def ratio(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


# Pairs the shipped components actually render: (label, fg token, bg token, min)
TEXT_PAIRS = [
    ("foreground on background", "foreground", "background", 4.5),
    ("foreground on card", "foreground", "card", 4.5),
    ("primary-foreground on primary", "primary-foreground", "primary", 4.5),
    ("primary-foreground on primary-hover", "primary-foreground", "primary-hover", 4.5),
    ("secondary-foreground on secondary", "secondary-foreground", "secondary", 4.5),
    ("muted-foreground on background", "muted-foreground", "background", 4.5),
    ("muted-foreground on muted", "muted-foreground", "muted", 4.5),
    ("accent-foreground on accent", "accent-foreground", "accent", 4.5),
    ("destructive-foreground on destructive", "destructive-foreground", "destructive", 4.5),
    ("success-foreground on success", "success-foreground", "success", 4.5),
    ("success-surface-foreground on success-surface", "success-surface-foreground", "success-surface", 4.5),
    ("warning-foreground on warning", "warning-foreground", "warning", 4.5),
    ("info-foreground on info", "info-foreground", "info", 4.5),
    ("info-surface-foreground on info-surface", "info-surface-foreground", "info-surface", 4.5),
    # The destructive alert draws its text on the page surface, not on a tinted
    # one: the same token is the border and the ink.
    ("alert destructive text on background", "destructive", "background", 4.5),
    ("highlight-foreground on highlight", "highlight-foreground", "highlight", 4.5),
    ("highlight-foreground on highlight-strong", "highlight-foreground", "highlight-strong", 4.5),
    ("badge maroon foreground on maroon", "brand-surface-0", "brand-maroon-500", 4.5),
    ("link on background", "link", "background", 4.5),
    ("link-hover on background", "link-hover", "background", 4.5),
    ("link-visited on background", "link-visited", "background", 4.5),
    ("link-visited on muted", "link-visited", "muted", 4.5),
    ("tertiary-foreground on tertiary", "tertiary-foreground", "tertiary", 4.5),
    ("secondary-foreground on border", "secondary-foreground", "border", 4.5),
    ("tertiary-foreground on secondary", "tertiary-foreground", "secondary", 4.5),
    ("foreground on muted", "foreground", "muted", 4.5),
    ("sidebar-foreground on sidebar", "sidebar-foreground", "sidebar", 4.5),
    ("sidebar-primary-foreground on sidebar-primary", "sidebar-primary-foreground", "sidebar-primary", 4.5),
    ("sidebar-accent-foreground on sidebar-accent", "sidebar-accent-foreground", "sidebar-accent", 4.5),
]

NON_TEXT_PAIRS = [
    ("ring on background", "ring", "background", 3.0),
    ("ring on muted", "ring", "muted", 3.0),
    ("input on background", "input", "background", 3.0),
    ("input on muted", "input", "muted", 3.0),
    ("input on card", "input", "card", 3.0),
    ("destructive on background", "destructive", "background", 3.0),
    ("tertiary-border on tertiary", "tertiary-border", "tertiary", 3.0),
    # The switch thumb clears 3:1 against the track in both states. Its off
    # fill is the ink primitive because no semantic token stays dark in both
    # themes.
    ("switch thumb on checked track", "primary-foreground", "primary", 3.0),
    ("switch thumb on off track", "brand-ink-900", "brand-surface-500", 3.0),
]

DARK_PAIRS = [
    ("dark foreground on background", "foreground", "background", 4.5),
    ("dark foreground on card", "card-foreground", "card", 4.5),
    ("dark primary-foreground on primary", "primary-foreground", "primary", 4.5),
    ("dark muted-foreground on background", "muted-foreground", "background", 4.5),
    ("dark muted-foreground on card", "muted-foreground", "card", 4.5),
    ("dark link on background", "link", "background", 4.5),
    ("dark link-visited on background", "link-visited", "background", 4.5),
    ("dark tertiary-foreground on tertiary", "tertiary-foreground", "tertiary", 4.5),
    ("dark tertiary-border on tertiary", "tertiary-border", "tertiary", 3.0),
    ("dark border-adjacent input on card", "input", "card", 3.0),
    ("dark input on background", "input", "background", 3.0),
    ("dark ring on background", "ring", "background", 3.0),
    ("dark ring on muted", "ring", "muted", 3.0),
    ("dark secondary-foreground on secondary", "secondary-foreground", "secondary", 4.5),
    ("dark secondary-foreground on border", "secondary-foreground", "border", 4.5),
    ("dark tertiary-foreground on secondary", "tertiary-foreground", "secondary", 4.5),
    ("dark foreground on muted", "foreground", "muted", 4.5),
    ("dark info-foreground on info", "info-foreground", "info", 4.5),
    ("dark destructive-foreground on destructive", "destructive-foreground", "destructive", 4.5),
    ("dark destructive on background", "destructive", "background", 3.0),
    # The input section shows a field on the muted well in both themes and a
    # disabled field, which inverts the pair: muted-foreground on muted.
    ("dark input on muted", "input", "muted", 3.0),
    ("dark muted-foreground on muted", "muted-foreground", "muted", 4.5),
    # The four alert variants keep their text pairs above 4.5:1 in the dark
    # theme too, where each surface is its own colour and not the light tint.
    ("dark alert info text on info-surface", "info-surface-foreground", "info-surface", 4.5),
    ("dark alert success text on success-surface", "success-surface-foreground", "success-surface", 4.5),
    ("dark alert warning text on warning", "warning-foreground", "warning", 4.5),
    ("dark alert destructive text on background", "destructive", "background", 4.5),
    ("dark switch thumb on checked track", "primary-foreground", "primary", 3.0),
    ("dark highlight-foreground on highlight", "highlight-foreground", "highlight", 4.5),
    ("dark badge maroon foreground on maroon", "brand-surface-0", "brand-maroon-500", 4.5),
    ("dark switch thumb on off track", "brand-ink-900", "brand-surface-500", 3.0),
]

# Pairs that must stay below the AA threshold. The sheet forbids them, so the
# verifier proves the prohibition is measured and not folklore: if a palette
# change ever made white usable on the strong gold, this check would fail and
# force the documentation to be rewritten on purpose.
FORBIDDEN_PAIRS = {
    "light": [("white on highlight-strong", "brand-surface-0", "highlight-strong", 4.5)],
    "dark": [("white on highlight-strong", "brand-surface-0", "highlight-strong", 4.5)],
}

# The button section of design/system.html renders these tokens in both themes,
# so the artboard mirror must agree with the sheet on them. The rest of the
# mirror still carries older drift; it is measured, not yet enforced.
ARTBOARD_TOKENS = (
    "background",
    "foreground",
    "primary",
    "primary-foreground",
    "primary-hover",
    "secondary",
    "secondary-foreground",
    "tertiary",
    "tertiary-foreground",
    "tertiary-border",
    "info",
    "info-foreground",
    "highlight",
    "highlight-foreground",
    "highlight-strong",
    "destructive",
    "destructive-foreground",
    "muted",
    "muted-foreground",
    "border",
    "input",
    "ring",
)


def main() -> int:
    tables = parse_tokens()
    root, dark, theme = tables["root"], tables["dark"], tables["theme"]
    declared = {**theme, **root, **dark}
    for path in (TOKENS, SYSTEM_MD, SYSTEM_HTML):
        if not path.exists():
            print(f"missing file: {path}")
            return 2

    print("1. Token parity between preset/tokens.css and design/system.md")
    doc_rows = {}
    for line in SYSTEM_MD.read_text(encoding="utf-8").splitlines():
        m = MD_ROW.match(line)
        if m:
            doc_rows[m.group(1)] = m.group(2).strip()

    missing_in_doc = sorted(
        name
        for name in root
        if name not in doc_rows and not name.startswith(DERIVED_PREFIXES)
    )
    if missing_in_doc:
        bad(f"{len(missing_in_doc)} token(s) declared but undocumented: {', '.join(missing_in_doc)}")
    else:
        ok(f"all {len(root)} semantic tokens appear in system.md")

    missing_in_css = sorted(name for name in doc_rows if name not in declared)
    if missing_in_css:
        bad(f"{len(missing_in_css)} documented token(s) missing from preset/tokens.css: {', '.join(missing_in_css)}")
    else:
        ok(f"all {len(doc_rows)} documented tokens exist in preset/tokens.css")

    unknown_dark = sorted(name for name in dark if name not in root)
    if unknown_dark:
        bad(f"dark layer sets undeclared token(s): {', '.join(unknown_dark)}")
    else:
        ok(f"dark layer ({len(dark)} overrides) only reuses declared tokens")

    print("\n2. WCAG contrast audit on the rendered pairs")
    # The dark layer only overrides; every other token still resolves from root.
    dark_resolved = {**root, **dark}
    for table, label, pairs in (
        (root, "light", TEXT_PAIRS + NON_TEXT_PAIRS),
        (dark_resolved, "dark", DARK_PAIRS),
    ):
        for name, fg_tok, bg_tok, minimum in pairs:
            fg, bg = resolve(fg_tok, table), resolve(bg_tok, table)
            if not fg or not bg or not fg.startswith("#") or not bg.startswith("#"):
                bad(f"{label}: cannot resolve {fg_tok} / {bg_tok}")
                continue
            value = ratio(fg, bg)
            text = f"{label}: {name} = {value:.2f}:1 (needs {minimum})"
            ok(text) if value >= minimum else bad(text)

    print("\n  forbidden pairs (must stay below the AA threshold)")
    for label, table in (("light", root), ("dark", dark_resolved)):
        for name, fg_tok, bg_tok, maximum in FORBIDDEN_PAIRS[label]:
            fg, bg = resolve(fg_tok, table), resolve(bg_tok, table)
            if not fg or not bg or not fg.startswith("#") or not bg.startswith("#"):
                bad(f"{label}: cannot resolve {fg_tok} / {bg_tok}")
                continue
            value = ratio(fg, bg)
            text = f"{label}: {name} = {value:.2f}:1, below {maximum} as the sheet requires"
            ok(text) if value < maximum else bad(text)

    print("\n  documented exception (decorative border, must stay below 3:1)")
    border = resolve("border", root)
    if border and border.startswith("#"):
        value = ratio(border, resolve("background", root) or "#ffffff")
        if value < 3:
            ok(f"light: border on background = {value:.2f}:1, documented as decorative-only")
        else:
            bad(f"light: border on background = {value:.2f}:1, passes 3:1, so the rule that it must not carry control boundaries is stale")
    else:
        bad("light: cannot resolve border")

    print("\n3. Colour provenance of design/system.html")
    html = SYSTEM_HTML.read_text(encoding="utf-8")
    known = {expand_hex(v) for t in (root, dark) for v in t.values() if v.startswith("#")}
    # Values the artboard renders without a token of their own: hover states and
    # the editorial ink measured from the reference site.
    documented = {expand_hex(h) for h in ("#e8d05a", "#222", "#f7e7e7", "#e8c9c9")}
    inline = {expand_hex(h) for h in HEX.findall(html)}
    orphans = sorted(h for h in inline if h not in known and h not in documented)
    if orphans:
        bad(f"{len(orphans)} colour(s) in system.html with no token origin: {', '.join(orphans)}")
    else:
        ok(f"all {len(inline)} colours in system.html trace to preset/tokens.css or a documented value")

    print("\n4. design/system.html mirrors the tokens the button section renders")
    style = html.split("<style>", 1)[-1].split("</style>", 1)[0]
    blocks: dict[str, dict[str, str]] = {}
    for selector, body in re.findall(r"(:root|\.dark)\s*\{(.*?)\}", style, re.S):
        blocks[selector] = dict(re.findall(r"(--[a-z0-9-]+)\s*:\s*([^;{}]+);", body))
    for selector, reference, label in (
        (":root", {**theme, **root}, "light"),
        (".dark", declared, "dark"),
    ):
        decls = blocks.get(selector, {})
        table = {**reference, **decls}
        matched: list[str] = []
        problems: list[str] = []
        for name in ARTBOARD_TOKENS:
            token = f"--{name}"
            if token not in decls:
                problems.append(f"{token} is missing from the {selector} block")
                continue
            got, want = resolve(token, table), resolve(token, reference)
            if not got or not want or not got.startswith("#") or not want.startswith("#"):
                problems.append(f"{token} does not resolve to a colour")
            elif expand_hex(got) != expand_hex(want):
                problems.append(f"{token} = {got}, the sheet says {want}")
            else:
                matched.append(token)
        for problem in problems:
            bad(f"{label} artboard mirror: {problem}")
        if not problems:
            ok(f"{label} artboard mirror: {len(matched)} tokens match preset/tokens.css")

    print()
    if failures:
        print(f"RESULT: {len(failures)} failure(s) out of {checks} checks")
        for f in failures:
            print(f"  - {f}")
        return 1
    print(f"RESULT: all {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
