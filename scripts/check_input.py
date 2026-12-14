#!/usr/bin/env python3
"""Input contract: the boundary token, the four states and the 44 px floor.

The component declares its states with Tailwind classes and the artboard mirrors
them in plain CSS. Nothing here renders a page: the check reads the declarations,
so a border on `--border` or a lost focus ring fails before anyone opens the
artboard. The rendered proof remains `design/system.html` in a browser.

The component half is the shared field contract in `field_contract.py`, which the
`textarea` check calls too; the artboard half is this shape's own four states.

Rules for the artboard:
  1. A `#input` section with the four states, named in both themes.
  2. `.input` declares the 44 px floor and never a fixed height.
  3. Focus draws the `--ring` outline 2 px off the border box, and the static
     twin sample draws the same ring.
  4. `aria-invalid` moves the border to `--destructive` and leaves the ring alone.
  5. `:disabled` paints the `--muted` surface.

Usage: check_input.py [component.tsx] [artboard.html]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from artboard_css import matrices, rules, section, styles_of
from control_height import FLOOR_PX
from field_contract import check_field

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENT = ROOT / "registry" / "ui" / "input.tsx"
DEFAULT_ARTBOARD = ROOT / "design" / "system.html"

STATES = ("reposo", "foco", "inválido", "deshabilitado")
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


def check_component(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    check_field(path.read_text(encoding="utf-8"), "component", ok, bad)


def check_artboard(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    html = path.read_text(encoding="utf-8")
    if re.search(r'<section class="component-section" id="input">', html):
        ok("artboard: the #input section exists")
    else:
        bad('artboard: no <section class="component-section" id="input">')

    themes = matrices(section(html, "input") or "")
    for theme in ("light", "dark"):
        if theme not in themes:
            bad(f"artboard: no {theme} matrix in the #input section")
            continue
        names = re.findall(r'<span class="variant-name">([^<]+)</span>', themes[theme])
        for state in STATES:
            if any(state in name for name in names):
                ok(f"artboard: the {state} state has a name in {theme}")
            else:
                bad(f"artboard: no sample named {state} in {theme}")

    selectors = rules(styles_of(html))

    body = selectors.get(".input")
    if body is None:
        bad("artboard: no .input rule to measure")
    else:
        if re.search(r"(?<![\w-])height\s*:", body):
            bad(f"artboard .input: fixes a height, which caps the field under {FLOOR_PX} px")
        else:
            ok("artboard .input: no fixed height")
        floor = re.search(r"min-height\s*:\s*(\d+(?:\.\d+)?)(px|rem)", body)
        if not floor:
            bad("artboard .input: no min-height, so the rendered height is unproven")
        else:
            value = round(float(floor.group(1)) * (16 if floor.group(2) == "rem" else 1))
            if value < FLOOR_PX:
                bad(f"artboard .input: min-height {value} px, under {FLOOR_PX} px")
            else:
                ok(f"artboard .input: min-height {value} px")

    for selector, expected in (
        (".input:focus-visible", "outline:3px solid var(--ring)"),
        (".input.is-focused", "outline:3px solid var(--ring)"),
    ):
        body = selectors.get(selector)
        if body is None:
            bad(f"artboard: no {selector} rule, so focus renders nothing")
        elif expected.replace(" ", "") not in body.replace(" ", ""):
            bad(f"artboard {selector}: does not declare {expected}")
        else:
            ok(f"artboard {selector}: draws the --ring outline")

    for selector in (".input:focus-visible", ".input.is-focused"):
        body = selectors.get(selector) or ""
        if "outline-offset:2px" in body.replace(" ", ""):
            ok(f"artboard {selector}: offsets the ring by 2 px")
        else:
            bad(f"artboard {selector}: no outline-offset of 2 px")

    body = selectors.get('.input[aria-invalid="true"]')
    if body is None:
        bad("artboard: no .input[aria-invalid=\"true\"] rule, so invalid renders nothing")
    else:
        if "border-color:var(--destructive)" in body.replace(" ", ""):
            ok('artboard .input[aria-invalid="true"]: border moves to --destructive')
        else:
            bad('artboard .input[aria-invalid="true"]: does not set border-color to --destructive')
        if "outline" in body:
            bad('artboard .input[aria-invalid="true"]: touches the outline, so an invalid field can lose its ring')
        else:
            ok('artboard .input[aria-invalid="true"]: leaves the focus ring alone')

    body = selectors.get(".input:disabled")
    if body is None:
        bad("artboard: no .input:disabled rule, so the disabled state renders nothing")
    else:
        if "background:var(--muted)" in body.replace(" ", ""):
            ok("artboard .input:disabled: surface is --muted")
        else:
            bad("artboard .input:disabled: surface is not --muted")


def main(argv: list[str]) -> int:
    component = Path(argv[1]) if len(argv) > 1 else DEFAULT_COMPONENT
    artboard = Path(argv[2]) if len(argv) > 2 else DEFAULT_ARTBOARD
    print("Input contract")
    print(f"\n1. Component: {component}")
    check_component(component)
    print(f"\n2. Artboard: {artboard}")
    check_artboard(artboard)
    print()
    if failures:
        print(f"RESULT: {len(failures)} failure(s) out of {checks} checks")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print(f"RESULT: all {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
