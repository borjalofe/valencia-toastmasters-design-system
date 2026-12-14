#!/usr/bin/env python3
"""Textarea contract: the shared field boundary, a derived three-line floor and
vertical-only resize.

The component half is the field contract in `field_contract.py`, the same one the
`input` check calls, plus what only a multi-line field has: the floor is three
lines and the resize axis is vertical.

The floor is not a number picked by eye and not a number copied into this file.
`--text-base` and `--leading-normal` are read from `preset/tokens.css` on every
run: today a line is 22.4 px and three lines are 67.2 px of text, and with 8 px
of padding above and below and 1 px of border on each side the control cannot be
shorter than 86 px (rounded up, because a floor is a whole pixel). Change the
type scale in the sheet and this floor moves with it.

Rules:
  1. Everything in `field_contract`: `--input` boundary, `--ring` focus,
     `--destructive` invalid border, `--muted` disabled pair, no fixed height.
  2. `resize-y` is declared and no other resize token is: a field pulled sideways
     leaves its column and there is no reflow that saves it.
  3. No `field-sizing-*`: autosize by CSS removes the floor and the internal
     scroll, which are the two things this shape promises.
  4. The floor clears three lines at `--text-base` and `--leading-normal`.
  5. The artboard section `#textarea` names five samples in both themes, and its
     `.textarea` rules mirror the component: floor, vertical resize, no fixed
     height, no hidden overflow, the `--ring` outline, the invalid border and the
     disabled surface.

Usage: check_textarea.py [component.tsx] [artboard.html]
"""

from __future__ import annotations

import math
import re
import sys
from pathlib import Path

from artboard_css import matrices, rules, section, styles_of
from field_contract import class_string, floors_of
from field_contract import check_field

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENT = ROOT / "registry" / "ui" / "textarea.tsx"
DEFAULT_ARTBOARD = ROOT / "design" / "system.html"

TOKENS = ROOT / "preset" / "tokens.css"
ROOT_FONT_PX = 16  # the browser default; the sheet publishes --text-base in rem
PADDING_PX = 16  # py-2, 8 px above and below
BORDER_PX = 2  # 1 px on each side
THREE_LINES_PX = 0  # set by derive_floor() from the token sheet
STATES = ("reposo", "foco", "inválido", "deshabilitado", "texto largo")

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


def token_value(name: str) -> str | None:
    """One declared value from the token sheet, with comments removed."""
    if not TOKENS.exists():
        return None
    styles = re.sub(r"/\*.*?\*/", "", TOKENS.read_text(encoding="utf-8"), flags=re.S)
    match = re.search(rf"(?<![\w-]){re.escape(name)}\s*:\s*([^;]+);", styles)
    return match.group(1).strip() if match else None


def length_px(value: str | None) -> float | None:
    """A length or a ratio as a number: rem scales by the root font, px does not."""
    if value is None:
        return None
    match = re.fullmatch(r"([0-9]*\.?[0-9]+)(px|rem)?", value.strip())
    if match is None:
        return None
    number = float(match.group(1))
    return number * ROOT_FONT_PX if match.group(2) == "rem" else number


def derive_floor() -> tuple[int, str]:
    """The three-line floor, computed from the token sheet on every run."""
    base_px = length_px(token_value("--text-base"))
    leading = length_px(token_value("--leading-normal"))
    if base_px is None or leading is None:
        bad("preset/tokens.css must declare --text-base and --leading-normal: the floor is read from them")
        return 0, "unavailable, the type scale is missing"
    floor = math.ceil(base_px * leading * 3) + PADDING_PX + BORDER_PX
    return floor, f"{base_px:g} px x {leading:g} x 3 + {PADDING_PX} + {BORDER_PX}"


def check_component(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    source = path.read_text(encoding="utf-8")
    check_field(
        source,
        "component",
        ok,
        bad,
        floor_px=THREE_LINES_PX,
        floor_reason="a long value would be clipped instead of scrolled",
    )

    tokens = class_string(source).split()

    if "resize-y" in tokens:
        ok("component: resize-y — the field is resized vertically")
    else:
        bad("component: no resize-y — the field cannot be resized at all, or not vertically")

    for token in tokens:
        base = token.split(":")[-1]
        if base == "resize":
            bad("component: resize — resizes in both directions, so the field leaves its column")
        elif base.startswith("resize-x"):
            bad(f"component: {base} — horizontal resize tears the field out of the column")
        elif base.startswith("resize-none"):
            bad(f"component: {base} — a field that cannot be resized is a one-line field")
        elif base.startswith("field-sizing-"):
            bad(f"component: {base} — autosize removes the floor and the internal scroll")
        else:
            continue
        break
    else:
        ok("component: no resize-x, no resize-none, no autosize")

    floors = floors_of(source)
    if floors and min(floors) >= THREE_LINES_PX:
        ok(f"component: floor {max(floors)} px clears three lines at {THREE_LINES_PX} px")
    elif floors:
        bad(f"component: floor {min(floors)} px, under the three-line minimum of {THREE_LINES_PX} px")


def check_artboard(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    html = path.read_text(encoding="utf-8")
    if re.search(r'<section class="component-section" id="textarea">', html):
        ok("artboard: the #textarea section exists")
    else:
        bad('artboard: no <section class="component-section" id="textarea">')

    themes = matrices(section(html, "textarea") or "")
    for theme in ("light", "dark"):
        if theme not in themes:
            bad(f"artboard: no {theme} matrix in the #textarea section")
            continue
        names = re.findall(r'<span class="variant-name">([^<]+)</span>', themes[theme])
        for state in STATES:
            if any(state in name for name in names):
                ok(f"artboard: the {state} sample has a name in {theme}")
            else:
                bad(f"artboard: no sample named {state} in {theme}")
        if re.search(r"<textarea[^>]*>[^<]{120,}</textarea>", themes[theme], re.S):
            ok(f"artboard: the {theme} long sample carries enough text to scroll")
        else:
            bad(f"artboard: the {theme} matrix has no textarea with a long value")

    selectors = rules(styles_of(html))

    body = selectors.get(".textarea")
    if body is None:
        bad("artboard: no .textarea rule to measure")
        return
    flat = body.replace(" ", "")

    if re.search(r"(?<![\w-])height\s*:", flat):
        bad("artboard .textarea: fixes a height, which caps the field and kills the internal scroll")
    else:
        ok("artboard .textarea: no fixed height")

    floor = re.search(r"min-height\s*:\s*(\d+(?:\.\d+)?)(px|rem)", body)
    if not floor:
        bad("artboard .textarea: no min-height, so the rendered height is unproven")
    else:
        value = round(float(floor.group(1)) * (16 if floor.group(2) == "rem" else 1))
        if value < THREE_LINES_PX:
            bad(f"artboard .textarea: min-height {value} px, under the three-line minimum of {THREE_LINES_PX} px")
        else:
            ok(f"artboard .textarea: min-height {value} px, above the {THREE_LINES_PX} px three-line floor")

    if "resize:vertical" in flat:
        ok("artboard .textarea: resizes vertically only")
    elif re.search(r"resize:", flat):
        bad("artboard .textarea: declares a resize that is not vertical")
    else:
        bad("artboard .textarea: no resize axis, so the handle does whatever the browser wants")

    if re.search(r"resize:\s*(?:both|horizontal)", flat):
        bad("artboard .textarea: resizes horizontally, which breaks the column")

    if "overflow:hidden" in flat:
        bad("artboard .textarea: hides the overflow, so long text has no scroll")
    else:
        ok("artboard .textarea: leaves the overflow scrollable")

    if "border:1pxsolidvar(--input)" in flat:
        ok("artboard .textarea: the boundary is --input")
    else:
        bad("artboard .textarea: the boundary is not 1px solid --input")

    if "background:var(--background)" in flat:
        ok("artboard .textarea: the surface is --background")
    else:
        bad("artboard .textarea: the surface is not --background")

    for selector, expected, message in (
        (".textarea:focus-visible", "outline:3pxsolidvar(--ring)", "draws the --ring outline"),
        (".textarea.is-focused", "outline:3pxsolidvar(--ring)", "draws the --ring outline"),
    ):
        body = selectors.get(selector)
        if body is None:
            bad(f"artboard: no {selector} rule, so focus renders nothing")
        elif expected not in body.replace(" ", ""):
            bad(f"artboard {selector}: does not {message}")
        else:
            ok(f"artboard {selector}: {message}")

    for selector in (".textarea:focus-visible", ".textarea.is-focused"):
        body = selectors.get(selector) or ""
        if "outline-offset:2px" in body.replace(" ", ""):
            ok(f"artboard {selector}: offsets the ring by 2 px")
        else:
            bad(f"artboard {selector}: no outline-offset of 2 px")

    body = selectors.get('.textarea[aria-invalid="true"]')
    if body is None:
        bad('artboard: no .textarea[aria-invalid="true"] rule, so invalid renders nothing')
    else:
        flat = body.replace(" ", "")
        if "border-color:var(--destructive)" in flat:
            ok('artboard .textarea[aria-invalid="true"]: border moves to --destructive')
        else:
            bad('artboard .textarea[aria-invalid="true"]: does not set border-color to --destructive')
        if "outline" in body:
            bad('artboard .textarea[aria-invalid="true"]: touches the outline, so an invalid field can lose its ring')
        else:
            ok('artboard .textarea[aria-invalid="true"]: leaves the focus ring alone')

    body = selectors.get(".textarea:disabled")
    if body is None:
        bad("artboard: no .textarea:disabled rule, so the disabled state renders nothing")
    elif "background:var(--muted)" in body.replace(" ", ""):
        ok("artboard .textarea:disabled: surface is --muted")
    else:
        bad("artboard .textarea:disabled: surface is not --muted")


def main(argv: list[str]) -> int:
    global THREE_LINES_PX
    component = Path(argv[1]) if len(argv) > 1 else DEFAULT_COMPONENT
    artboard = Path(argv[2]) if len(argv) > 2 else DEFAULT_ARTBOARD
    print("Textarea contract")
    THREE_LINES_PX, detail = derive_floor()
    print(f"  three-line floor: {THREE_LINES_PX} px ({detail}) from preset/tokens.css")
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
