#!/usr/bin/env python3
"""Alert contract: four severities, four token pairs and a role per severity.

An alert is text a person has to be able to read, twice if needed: it is never
dismissed or timed out in v0.1, and its colour is never the only carrier of the
severity. The four variants each own one token pair, the `destructive` one is
the only outline and the only one announced with `role="alert"`, and every
declared pair has to clear 4.5:1 in both themes — measured by
`scripts/verify_tokens.py`, whose declarations this check proves.

Rules:
  1. The component ships exactly the four variants, each with its own token
     pair: tinted surfaces for info, success and warning, and an outline drawn
     with `--destructive` as border and as text on `--background`.
  2. `success` never hardcodes the raw Bootstrap green; the derived foreground
     `--success-surface-foreground` carries the contrast.
  3. There is no dismiss control, no timer and no `sonner`: a persistent message
     is not a toast and does not disappear on its own.
  4. The role is derived from the variant — `alert` for destructive, `status`
     for the other three — so a caller cannot announce a destructive message
     politely, nor a quiet one urgently.
  5. Title and description are separate slots; the icon is optional and, when
     present, the type requires `iconLabel`, rendered as the accessible name of
     a wrapper with `role="img"`.
  6. The artboard ships the four variants in both themes with the right role,
     title, description and named icon, and no button inside any alert.
  7. The section CSS paints each variant from its own tokens, including the
     destructive border and the page surface behind its text.
  8. `verify_tokens.py` declares the four alert text pairs per theme.

Usage: check_alert.py [component.tsx] [artboard.html]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from artboard_css import matrices, rules, section, styles_of

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENT = ROOT / "registry" / "ui" / "alert.tsx"
DEFAULT_ARTBOARD = ROOT / "design" / "system.html"
VERIFY_TOKENS = ROOT / "scripts" / "verify_tokens.py"

VARIANTS = {
    "info": (
        ("border-[var(--info-surface)]", "the info border is --info-surface"),
        ("bg-[var(--info-surface)]", "the info surface is --info-surface"),
        ("text-[var(--info-surface-foreground)]", "the info text is --info-surface-foreground"),
    ),
    "success": (
        ("border-[var(--success-surface)]", "the success border is --success-surface"),
        ("bg-[var(--success-surface)]", "the success surface is --success-surface"),
        (
            "text-[var(--success-surface-foreground)]",
            "the success text is the derived --success-surface-foreground",
        ),
    ),
    "warning": (
        ("border-[var(--warning)]", "the warning border is --warning"),
        ("bg-[var(--warning)]", "the warning surface is --warning"),
        ("text-[var(--warning-foreground)]", "the warning text is --warning-foreground"),
    ),
    "destructive": (
        ("border-destructive", "the destructive border is --destructive"),
        ("bg-background", "the destructive text sits on the page surface"),
        ("text-destructive", "the destructive ink is --destructive itself"),
    ),
}
ROLES = {"info": "status", "success": "status", "warning": "status", "destructive": "alert"}
FORBIDDEN_CODE = (
    ("sonner", "a persistent alert is not a toast"),
    ("useEffect", "an alert has no timer to arm"),
    ("setTimeout", "an alert never disappears on its own"),
    ("setInterval", "an alert never disappears on its own"),
    ("onClick", "an alert is not dismissible in v0.1"),
    ("#5cb85c", "the raw Bootstrap success green is never used"),
    ("#428442", "the raw success token is not the alert ink"),
    ("opacity", "severity is carried by tokens, never transparency"),
)
FORBIDDEN_ARTBOARD = (
    ("sonner", "a persistent alert is not a toast"),
    ("alert-dismiss", "an alert has no dismiss control"),
)

failures: list[str] = []
checks = 0


def ok(message: str) -> None:
    global checks
    checks += 1
    print(f"  PASS  {message}")


def bad(message: str) -> None:
    global checks
    checks += 1
    failures.append(message)
    print(f"  FAIL  {message}")


def variant_block(source: str) -> str:
    match = re.search(r"const alertVariantClasses = \{(.*?)\n\}", source, re.S)
    return match.group(1) if match else ""


def check_component(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    source = path.read_text(encoding="utf-8")
    code = re.sub(r"/\*.*?\*/", "", source, flags=re.S)
    code = re.sub(r"(?m)^\s*//.*$", "", code)
    block = variant_block(source)

    if not block:
        bad("component: no alertVariantClasses map to measure")
        return
    keys = re.findall(r"(?m)^\s*([a-z]+):", block)
    if set(keys) == set(VARIANTS) and len(keys) == len(VARIANTS):
        ok("component: exactly four variants, one per severity")
    else:
        bad(f"component: variants are {sorted(keys)}, wanted exactly {sorted(VARIANTS)}")

    for variant, expectations in VARIANTS.items():
        for literal, reason in expectations:
            if literal in block:
                ok(f"component {variant}: {literal} — {reason}")
            else:
                bad(f"component {variant}: no {literal} — {reason}")

    for literal, reason in FORBIDDEN_CODE:
        if literal in code:
            bad(f"component: {literal} — {reason}")
        else:
            ok(f"component: no {literal} — {reason}")

    if 'variant === "destructive" ? "alert" : "status"' in code and "role={role}" in code:
        ok("component: the role is derived from the variant, alert only for destructive")
    else:
        bad('component: does not derive role from the variant (destructive -> "alert", others -> "status")')

    if re.search(r'role="(?:alert|status)"', code):
        bad("component: hardcodes a role literal instead of deriving it from the variant")
    else:
        ok("component: declares no hardcoded role literal")

    for slot in ("alert-title", "alert-description", "alert-icon"):
        if f'data-slot="{slot}"' in code:
            ok(f"component: ships the {slot} slot")
        else:
            bad(f"component: no {slot} slot")

    if "title: string" in code and "description?: string" in code:
        ok("component: the title is required and the description is optional")
    else:
        bad("component: the type does not require a title with an optional description")

    if 'role="img"' in code and "aria-label={iconLabel}" in code:
        ok("component: the icon wrapper is a named image, not a bare glyph")
    else:
        bad("component: the icon carries no accessible name")

    if re.search(r"\bicon: React\.ReactNode\b", code) and re.search(r"\biconLabel: string\b", code):
        ok("component: an icon requires an iconLabel in the type")
    else:
        bad("component: the type does not tie an icon to an iconLabel")


def check_artboard(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    html = path.read_text(encoding="utf-8")
    body = section(html, "alert")
    if body is None:
        bad('artboard: no <section class="component-section" id="alert">')
        return
    ok("artboard: the #alert section exists")

    if "<button" in body:
        bad("artboard: the alert section renders a button, and an alert is not dismissible")
    else:
        ok("artboard: no button inside any alert")

    for literal, reason in FORBIDDEN_ARTBOARD:
        if literal in body:
            bad(f"artboard: {literal} — {reason}")
        else:
            ok(f"artboard: no {literal} — {reason}")

    themes = matrices(body)
    for theme in ("light", "dark"):
        if theme not in themes:
            bad(f"artboard: no {theme} matrix in the section, so one theme is unproven")
            continue
        sample = themes[theme]
        nodes = re.findall(
            r'<div class="alert alert-([a-z]+)" role="([a-z]+)"', sample
        )
        found = {variant: role for variant, role in nodes}
        if len(nodes) == len(VARIANTS):
            ok(f"artboard {theme}: renders {len(nodes)} alerts, one per variant")
        else:
            bad(f"artboard {theme}: renders {len(nodes)} alerts, wanted {len(VARIANTS)}")
        for variant, role in ROLES.items():
            if variant not in found:
                bad(f"artboard {theme}: no {variant} alert")
            elif found[variant] != role:
                bad(f"artboard {theme}: {variant} is role=\"{found[variant]}\", wanted \"{role}\"")
            else:
                ok(f"artboard {theme}: {variant} carries role=\"{role}\"")

        titles = len(re.findall(r'class="alert-title"', sample))
        descriptions = len(re.findall(r'class="alert-description"', sample))
        if titles == len(VARIANTS) and descriptions == len(VARIANTS):
            ok(f"artboard {theme}: every alert has a title and a description")
        else:
            bad(f"artboard {theme}: {titles} title(s) and {descriptions} description(s) for {len(VARIANTS)} alerts")

        icons = re.findall(r'<span class="alert-icon" role="img" aria-label="([^"]+)"', sample)
        if len(icons) == len(VARIANTS) and all(label.strip() for label in icons):
            ok(f"artboard {theme}: every icon is a named image")
        else:
            bad(f"artboard {theme}: {len(icons)} named icon(s) for {len(VARIANTS)} alerts")

        if 'class="alert-icon"' in sample and sample.count('aria-hidden="true"') >= len(VARIANTS):
            ok(f"artboard {theme}: the glyphs inside the named wrappers are hidden")
        else:
            bad(f"artboard {theme}: the glyphs are not hidden inside the named wrappers")

    selectors = rules(styles_of(html))
    base = selectors.get(".alert")
    if base is None:
        bad("artboard: no .alert rule")
    else:
        compact = base.replace(" ", "")
        if "display:flex" in compact and "border:1pxsolid" in compact:
            ok("artboard .alert: a bordered flex surface")
        else:
            bad("artboard .alert: is not a bordered flex surface")
        if "border-radius:var(--radius-md)" in compact:
            ok("artboard .alert: takes --radius-md")
        else:
            bad("artboard .alert: does not take --radius-md")

    css_rules = (
        (
            ".alert-info",
            (
                ("border-color:var(--info-surface)", "the info border is --info-surface"),
                ("background:var(--info-surface)", "the info surface is --info-surface"),
                ("color:var(--info-surface-foreground)", "the info text is --info-surface-foreground"),
            ),
        ),
        (
            ".alert-success",
            (
                ("border-color:var(--success-surface)", "the success border is --success-surface"),
                ("background:var(--success-surface)", "the success surface is --success-surface"),
                (
                    "color:var(--success-surface-foreground)",
                    "the success text is --success-surface-foreground",
                ),
            ),
        ),
        (
            ".alert-warning",
            (
                ("border-color:var(--warning)", "the warning border is --warning"),
                ("background:var(--warning)", "the warning surface is --warning"),
                ("color:var(--warning-foreground)", "the warning text is --warning-foreground"),
            ),
        ),
        (
            ".alert-destructive",
            (
                ("border-color:var(--destructive)", "the destructive border is --destructive"),
                ("background:var(--background)", "the destructive text sits on --background"),
                ("color:var(--destructive)", "the destructive ink is --destructive"),
            ),
        ),
    )
    for selector, expectations in css_rules:
        found = selectors.get(selector)
        if found is None:
            bad(f"artboard: no {selector} rule")
            continue
        compact = found.replace(" ", "")
        for declared, reason in expectations:
            if declared in compact:
                ok(f"artboard {selector}: {reason}")
            else:
                bad(f"artboard {selector}: does not declare {declared}")


def check_tokens() -> None:
    if not VERIFY_TOKENS.exists():
        bad("tokens: scripts/verify_tokens.py does not exist, so alert contrast is unmeasured")
        return
    source = VERIFY_TOKENS.read_text(encoding="utf-8")
    pairs = (
        (
            '("info-surface-foreground on info-surface", "info-surface-foreground", "info-surface", 4.5)',
            "the light info text pair is measured",
        ),
        (
            '("success-surface-foreground on success-surface", "success-surface-foreground", "success-surface", 4.5)',
            "the light success text pair is measured",
        ),
        (
            '("warning-foreground on warning", "warning-foreground", "warning", 4.5)',
            "the light warning text pair is measured",
        ),
        (
            '("alert destructive text on background", "destructive", "background", 4.5)',
            "the light destructive text pair is measured",
        ),
        (
            '("dark alert info text on info-surface", "info-surface-foreground", "info-surface", 4.5)',
            "the dark info text pair is measured",
        ),
        (
            '("dark alert success text on success-surface", "success-surface-foreground", "success-surface", 4.5)',
            "the dark success text pair is measured",
        ),
        (
            '("dark alert warning text on warning", "warning-foreground", "warning", 4.5)',
            "the dark warning text pair is measured",
        ),
        (
            '("dark alert destructive text on background", "destructive", "background", 4.5)',
            "the dark destructive text pair is measured",
        ),
    )
    for literal, reason in pairs:
        if literal in source:
            ok(f"tokens: {reason}")
        else:
            bad(f"tokens: verify_tokens.py lacks {literal}, so {reason} is unproven")


def main(argv: list[str]) -> int:
    component = Path(argv[1]) if len(argv) > 1 else DEFAULT_COMPONENT
    artboard = Path(argv[2]) if len(argv) > 2 else DEFAULT_ARTBOARD
    check_component(component)
    check_artboard(artboard)
    check_tokens()
    if failures:
        print(f"\nRESULT: {len(failures)} failure(s) out of {checks} checks")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print(f"\nRESULT: all {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
