#!/usr/bin/env python3
"""Contract check for the SiteHeader block (V01-18).

Read-only. Verifies the block in `registry/blocks/site-header/site-header.tsx`,
its artboard section `#site-header`, the sheet rule and the block doc:

1. The block is a client component with the parts the issue names.
2. Brand chrome: `--brand-maroon-600` top bar, the gradient from
   `--brand-maroon-400` to `--brand-maroon-700`, `--container-nav` and sticky
   with `--z-sticky`.
3. Focus: the header declares `--site-header-height`, focusables carry
   `scroll-mt-[var(--site-header-height)]`, and the artboard pads scrolling with
   the same height; on the brand gradient the ring is `--brand-surface-0`.
4. Navigation opens on click and keys, never on hover: no pointer-enter
   handler, no hover reveal, panels driven by `hidden` and `aria-expanded`.
5. The mobile disclosure is the block's own: `aria-expanded`, `aria-controls`,
   focus contained on `Tab`, closed on `Escape`, focus back to the opener; no
   Sheet and no NavigationMenu import.
6. Search uses `Input` and `Button` and is visible from `md`.
7. The artboard shows desktop, mobile closed and mobile open in both themes,
   with the markup the states need, and the section lists the tokens.
8. The sheet has the SiteHeader rule with the click reason and the block doc
   lists tokens, states and the reason.

Exit code 0 only when all pass. Run: python3 scripts/check_site_header.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "registry" / "blocks" / "site-header" / "site-header.tsx"
ARTBOARD = ROOT / "design" / "system.html"
SHEET = ROOT / "design" / "system.md"
DOC = ROOT / "docs" / "blocks" / "site-header.md"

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


def check(condition: bool, success: str, failure: str) -> None:
    if condition:
        ok(success)
    else:
        bad(failure)


def body_of(source: str, name: str) -> str:
    match = re.search(rf"function\s+{re.escape(name)}\s*\(", source)
    if not match:
        return ""
    start = source.find(") {", match.start())
    if start == -1:
        return ""
    depth = 0
    for index in range(start + 1, len(source)):
        character = source[index]
        if character == "{":
            depth += 1
        elif character == "}":
            depth -= 1
            if depth == 0:
                return source[start + 1 : index]
    return ""


def section_body(html: str, slug: str) -> str:
    marker = f'<section class="component-section" id="{slug}">'
    start = html.find(marker)
    if start == -1:
        return ""
    end = html.find("</section>", start)
    return html[start : end + len("</section>")] if end != -1 else ""


def strip_comments(source: str) -> str:
    return re.sub(r"/\*.*?\*/", "", source, flags=re.DOTALL)


def main() -> int:
    if not COMPONENT.exists():
        bad("registry/blocks/site-header/site-header.tsx is missing")
        print(f"\nRESULT: {len(failures)} FAILED, {checks - len(failures)} passed")
        return 1

    source = COMPONENT.read_text()
    code = strip_comments(source)
    html = ARTBOARD.read_text()
    sheet = SHEET.read_text()
    doc = DOC.read_text() if DOC.exists() else ""

    # 1. shape and exports
    check('"use client"' in code, "the block is a client component", "the block is not a client component")
    for part in ("SiteHeader", "NavSubmenu", "SiteSearch", "SiteNavItem", "SiteHeaderProps"):
        check(re.search(rf"\b{part}\b", code) is not None, f"the block defines {part}", f"the block is missing {part}")
    check(
        re.search(r"export\s*\{[^}]*\bSiteHeader\b", code) is not None,
        "the block exports SiteHeader",
        "the block does not export SiteHeader",
    )
    check(
        re.search(r"export\s+type\s+SiteNavItem\b", code) is not None,
        "the block exports the SiteNavItem type",
        "the block does not export the SiteNavItem type",
    )

    # 2. brand chrome
    header = body_of(code, "SiteHeader")
    check('data-slot="site-header"' in header, "the root carries data-slot=site-header", "the root has no data-slot=site-header")
    check("sticky top-0" in header, "the header is sticky to the top", "the header is not sticky")
    check("z-[var(--z-sticky)]" in header, "the header stacks with --z-sticky", "the header does not use --z-sticky")
    check("h-[2.625rem]" in header and "var(--brand-maroon-600)" in header, "the top bar is 42px in --brand-maroon-600", "the top bar is not --brand-maroon-600 at 42px")
    check(
        "linear-gradient(180deg,var(--brand-maroon-400),var(--brand-maroon-700))" in header,
        "the band paints the brand gradient from --brand-maroon-400 to --brand-maroon-700",
        "the band does not paint the brand gradient from #892c3b to #69212d",
    )
    check(
        "max-w-[var(--container-nav)]" in header,
        "the content is inside --container-nav",
        "the content is not inside --container-nav",
    )

    # 3. focus not obscured
    check(
        "[--site-header-height:9rem]" in header,
        "the header declares --site-header-height at 9rem",
        "the header does not declare --site-header-height at 9rem",
    )
    check(
        "scroll-mt-[var(--site-header-height)]" in code,
        "the header focusables carry scroll-margin from --site-header-height",
        "the header focusables have no scroll-margin from --site-header-height",
    )
    check(
        "scroll-padding-top:9rem" in html,
        "the artboard pads scrolling with the header height",
        "the artboard does not pad scrolling with the header height",
    )
    check(
        "ring-[var(--brand-surface-0)]" in code and "ring-offset-[var(--brand-maroon-700)]" in code,
        "on the brand gradient the ring is --brand-surface-0 over --brand-maroon-700",
        "the header ring is not --brand-surface-0 over --brand-maroon-700",
    )
    check(
        "focus-visible:ring-[var(--ring)]" not in code,
        "the header does not use --ring on the brand gradient",
        "the header uses --ring on the brand gradient",
    )

    # 4. no hover opening
    for forbidden in ("onMouseEnter", "onMouseOver", "onPointerEnter", "onPointerOver", "group-hover:", "peer-hover:"):
        check(
            forbidden not in code,
            f"the block does not use {forbidden}",
            f"the block opens on {forbidden}",
        )
    check("hidden={!open}" in code, "the submenu panel is driven by the hidden attribute", "the submenu panel is not driven by the hidden attribute")
    check("aria-expanded={open}" in code, "the submenu trigger announces aria-expanded", "the submenu trigger does not announce aria-expanded")
    check("aria-controls={panelId}" in code, "the submenu trigger points at its panel", "the submenu trigger does not point at its panel")
    check("onClick={() => setOpen((value) => !value)}" in code, "the submenu opens on click", "the submenu does not open on click")
    for key in ("ArrowDown", "ArrowUp", "Escape"):
        check(f'"{key}"' in code, f"the submenu handles {key}", f"the submenu does not handle {key}")

    # 5. mobile disclosure
    check("aria-expanded={mobileOpen}" in header, "the mobile toggle announces aria-expanded", "the mobile toggle does not announce aria-expanded")
    check("aria-controls={mobileId}" in header, "the mobile toggle points at its panel", "the mobile toggle does not point at its panel")
    check("hidden={!mobileOpen}" in header, "the mobile panel is driven by the hidden attribute", "the mobile panel is not driven by the hidden attribute")
    panel_handler = body_of(code, "SiteHeader")
    check('event.key !== "Tab"' in panel_handler, "the mobile panel handles Tab", "the mobile panel does not handle Tab")
    check("event.shiftKey" in panel_handler, "the mobile panel wraps backwards with Shift+Tab", "the mobile panel does not wrap with Shift+Tab")
    check(
        'event.key === "Escape" && mobileOpen' in header,
        "Escape closes the mobile disclosure",
        "Escape does not close the mobile disclosure",
    )
    check(
        "openerRef.current?.focus()" in code,
        "the mobile disclosure returns focus to the button that opened it",
        "the mobile disclosure does not return focus to its opener",
    )
    check(
        "triggerRef.current?.focus()" in code,
        "the submenu returns focus to its trigger",
        "the submenu does not return focus to its trigger",
    )
    for forbidden_import in ("sheet", "navigation-menu", "NavigationMenu", "Sheet"):
        check(
            forbidden_import not in code,
            f"the block does not use {forbidden_import}",
            f"the block uses {forbidden_import}, which arrives in a later version",
        )

    # 6. search
    check('from "@/registry/ui/input"' in code and "<Input" in code, "the search uses the Input component", "the search does not use the Input component")
    check('from "@/registry/ui/button"' in code and "<Button" in code, "the search uses the Button component", "the search does not use the Button component")
    check(
        "<search" in code and "</search>" in code and "hidden md:flex" in code,
        "the search is a search landmark visible from md",
        "the search is not a search landmark visible from md",
    )
    check(
        'htmlFor={id}' in code,
        "the search input is labelled",
        "the search input has no label",
    )

    # 7. artboard
    section = section_body(html, "site-header")
    check(section != "", "the artboard has the site-header section", "the artboard has no #site-header section")
    if section:
        check('class="matrix" data-theme="light"' in section, "the section has a light matrix", "the section has no light matrix")
        check('class="matrix" data-theme="dark"' in section, "the section has a dark matrix", "the section has no dark matrix")
        split = section.split('class="matrix" data-theme="dark"')
        light = split[0]
        dark = split[1] if len(split) > 1 else ""
        for name, part in (("light", light), ("dark", dark)):
            for variant in ("Escritorio", "Móvil cerrado", "Móvil abierto"):
                check(
                    f'<span class="variant-name">{variant}</span>' in part,
                    f"{name}: the {variant} variant is shown",
                    f"{name}: the {variant} variant is missing",
                )
            check(part.count('data-layout="desktop"') >= 1, f"{name}: the desktop layout is present", f"{name}: the desktop layout is missing")
            check(part.count('data-layout="mobile"') >= 2, f"{name}: both mobile states are present", f"{name}: the mobile states are missing")
            check(part.count('data-state="closed"') >= 1, f"{name}: the closed mobile state is present", f"{name}: the closed mobile state is missing")
            check(part.count('data-state="open"') >= 1, f"{name}: the open mobile state is present", f"{name}: the open mobile state is missing")
            check('aria-expanded="true"' in part, f"{name}: an expanded trigger is shown", f"{name}: no expanded trigger is shown")
            check('aria-expanded="false"' in part, f"{name}: a collapsed trigger is shown", f"{name}: no collapsed trigger is shown")
            check('aria-label="Cerrar menú"' in part, f"{name}: the open disclosure offers its close label", f"{name}: the open disclosure has no close label")
            check('aria-label="Abrir menú"' in part, f"{name}: the closed disclosure offers its open label", f"{name}: the closed disclosure has no open label")
            check('role="search"' in part, f"{name}: the search landmark is shown", f"{name}: the search landmark is missing")
            check('class="site-header-submenu"' in part, f"{name}: the submenu panel is shown", f"{name}: the submenu panel is missing")
            check('class="site-header-bar"' in part and 'class="site-header-band"' in part, f"{name}: the bar and the gradient are drawn", f"{name}: the bar or the gradient is missing")
            check('class="site-header-frame"' in part, f"{name}: the mobile states sit in a narrow frame", f"{name}: the mobile frame is missing")
        tokens = re.findall(r"<li><code>(--[a-z0-9-]+)</code></li>", section)
        for token in (
            "--brand-maroon-600",
            "--brand-maroon-400",
            "--brand-maroon-700",
            "--container-nav",
            "--z-sticky",
            "--brand-surface-0",
        ):
            check(token in tokens, f"the section lists {token}", f"the section does not list {token}")

    # artboard CSS
    styles = re.search(r"<style>(.*?)</style>", html, re.DOTALL)
    css = styles.group(1) if styles else ""
    check(".site-header-submenu{" in css, "the artboard styles the submenu", "the artboard has no submenu style")
    check(
        not re.search(r"[^{}]*\.site-header-(?:submenu|panel)[^{}]*:hover[^{}]*\{", css),
        "no hover rule reveals the submenu or the mobile panel",
        "a hover rule reveals the submenu or the mobile panel",
    )
    check(
        'data-layout="mobile"' in css and 'data-state="open"' in css,
        "the artboard switches states by data attributes, not by hover",
        "the artboard does not switch states by data attributes",
    )

    # artboard script
    script = html.split("<script>")[-1] if "<script>" in html else ""
    check("setMenu" in script and "ArrowDown" in script, "the artboard demo opens the submenu on keys", "the artboard demo does not open the submenu on keys")
    check("Escape" in script and "toggle.focus()" in script, "the artboard demo closes on Escape and returns focus", "the artboard demo does not return focus on Escape")

    # 8. sheet and doc
    check(
        re.search(r"^- SiteHeader:", sheet, re.MULTILINE) is not None,
        "the sheet has a SiteHeader rule",
        "the sheet has no SiteHeader rule",
    )
    rule_match = re.search(r"^- SiteHeader:.*$", sheet, re.MULTILINE)
    rule = rule_match.group(0) if rule_match else ""
    check("click" in rule, "the sheet states the click-only navigation", "the sheet does not state the click-only navigation")
    check("hover" in rule, "the sheet states that hover never opens a submenu", "the sheet does not state the hover exclusion")
    check("aria-expanded" in rule, "the sheet states the disclosure contract", "the sheet does not state the disclosure contract")
    check(doc != "", "docs/blocks/site-header.md exists", "docs/blocks/site-header.md is missing")
    if doc:
        for token in ("--brand-maroon-600", "--brand-maroon-400", "--brand-maroon-700", "--container-nav", "--z-sticky"):
            check(token in doc, f"the block doc names {token}", f"the block doc does not name {token}")
        check("click" in doc and "hover" in doc, "the block doc gives the click-only reason", "the block doc does not give the click-only reason")
        check("Esc" in doc and "aria-expanded" in doc, "the block doc documents the disclosure states", "the block doc does not document the disclosure states")
        check("--site-header-height" in doc, "the block doc documents the sticky focus offset", "the block doc does not document the sticky focus offset")

    passed = checks - len(failures)
    if failures:
        print(f"\nRESULT: {len(failures)} FAILED, {passed} passed")
        return 1
    print(f"\nRESULT: all {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
