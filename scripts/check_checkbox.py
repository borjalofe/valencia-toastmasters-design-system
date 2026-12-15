#!/usr/bin/env python3
"""Checkbox contract: a 44 px target, an 18 px box and an announced mixed state.

The checkbox is the first control whose visible mark is smaller than its hit
area, and the first one with three checked states. Both facts are easy to break
silently: shrink the button and the mark still looks right while the thumb
misses; draw the indeterminate state with the check mark and it looks checked to
everyone who cannot hear `aria-checked="mixed"`. The check reads the
declarations and the markup; the rendered proof is `design/system.html` in a
browser.

Rules:
  1. The root is the Radix checkbox: the primitive is imported and rendered, so
     `checked="indeterminate"` becomes `aria-checked="mixed"` in the DOM.
  2. The component declares no `aria-checked` of its own: a second source of
     truth for the state would disagree with the first.
  3. The hit target clears the 44 px floor while the visible box stays 18 px, so
     the floor does not inflate the mark.
  4. The box is `--radius-sm` with the `--input` boundary on `--background`,
     and the checked and indeterminate fills are `--primary` with
     `--primary-foreground` glyphs.
  5. Focus is one ring: `outline-3`, `outline-offset-2`, `outline-ring`, and
     nothing turns the outline off.
  6. Disabled is the `--muted` / `--muted-foreground` pair, by specificity and
     not by opacity.
  7. Indeterminate draws a dash: the two glyphs are separate, and the mixed one
     never shows the check mark.
  8. The artboard ships the five samples in both themes, announces `mixed`, and
     every `<label for>` of the section resolves to an id in that section. The
     section CSS states the 44 px target, the 8 px row gap, the box radius, the
     fill, the ring and the disabled pair.

Usage: check_checkbox.py [component.tsx] [artboard.html]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from artboard_css import matrices, rules, section, styles_of
from control_height import FLOOR_PX, scan
from field_contract import class_string

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENT = ROOT / "registry" / "ui" / "checkbox.tsx"
DEFAULT_ARTBOARD = ROOT / "design" / "system.html"

REQUIRED_ROOT = (
    ("min-h-11", "the hit target clears the 44 px touch floor"),
    ("min-w-11", "the target is 44 px wide too, not a thin strip"),
    ("focus-visible:outline-3", "focus draws a 3 px ring"),
    ("focus-visible:outline-offset-2", "the ring sits 2 px off the control"),
    ("focus-visible:outline-ring", "the ring uses --ring"),
    ("disabled:cursor-not-allowed", "a disabled checkbox does not pretend to be clickable"),
)
REQUIRED_BOX = (
    ("size-[18px]", "the visible box stays 18 px, smaller than the target"),
    ("rounded-sm", "the box takes --radius-sm"),
    ("border-input", "the rest boundary is --input, never --border"),
    ("bg-background", "the unchecked surface is --background"),
    ("text-primary-foreground", "the glyph is drawn in --primary-foreground"),
    ("group-data-[state=checked]:bg-primary", "checked fills with --primary"),
    ("group-data-[state=checked]:border-primary", "checked borders with --primary"),
    ("group-data-[state=indeterminate]:bg-primary", "mixed fills with --primary"),
    ("group-data-[state=indeterminate]:border-primary", "mixed borders with --primary"),
    ("group-data-[disabled]:border-input", "disabled keeps the --input boundary"),
    ("group-data-[disabled]:bg-muted", "disabled uses the --muted surface"),
    ("group-data-[disabled]:text-muted-foreground", "disabled glyph is --muted-foreground"),
)
FORBIDDEN = (
    ("border-border", "the border must not come from --border, which fails 3:1"),
    ("outline-none", "the outline must never be switched off"),
    ("outline-0", "the outline must never be switched off"),
    ("opacity", "disabled is the muted pair, never transparency"),
)
SAMPLES = ("sin marcar", "marcado", "indeterminado", "deshabilitado", "con foco")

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


def block_of(source: str, name: str) -> str:
    """The class literals of one named array declaration."""
    match = re.search(rf"const {name} = \[(.*?)\]\.join", source, re.S)
    return class_string(match.group(1)) if match else ""


def check_component(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    source = path.read_text(encoding="utf-8")
    # Comments explain the contract; they are prose, not declarations, so a rule
    # quoted in a comment must not read as the rule itself.
    code = re.sub(r"/\*.*?\*/", "", source, flags=re.S)
    root = block_of(source, "checkboxClasses")
    box = block_of(source, "boxClasses")
    tokens = class_string(source).split()

    if re.search(r'from "@radix-ui/react-checkbox"', source):
        ok("component: imports the Radix checkbox primitive")
    else:
        bad("component: no @radix-ui/react-checkbox import")

    if "CheckboxPrimitive.Root" in source:
        ok("component: renders CheckboxPrimitive.Root")
    else:
        bad("component: does not render CheckboxPrimitive.Root")

    for name, scope, required in (("root", root, REQUIRED_ROOT), ("box", box, REQUIRED_BOX)):
        if not scope:
            bad(f"component: no {name} class list to measure")
            continue
        scope_tokens = scope.split()
        for token, reason in required:
            if token in scope_tokens:
                ok(f"component {name}: {token} — {reason}")
            else:
                bad(f"component {name}: no {token} — {reason}")

    for token, reason in FORBIDDEN:
        offenders = [entry for entry in tokens if entry.split(":")[-1].startswith(token)]
        if offenders:
            bad(f"component: {', '.join(offenders)} — {reason}")
        else:
            ok(f"component: no {token} — {reason}")

    if root:
        heights, problems = scan(root)
        for problem in problems:
            bad(f"component root: {problem}")
        fixed = [value for token, value in heights if not token.startswith("min-h-")]
        floors = [value for token, value in heights if token.startswith("min-h-")]
        if fixed:
            bad(f"component root: fixes {min(fixed)} px of height, so the touch target is not a floor")
        else:
            ok("component root: no fixed height, only a floor")
        if not floors:
            bad("component root: declares no floor, so 44 px is unproven")
        elif min(floors) < FLOOR_PX:
            bad(f"component root: floor {min(floors)} px, under the {FLOOR_PX} px minimum")
        else:
            ok(f"component root: floor of {max(floors)} px, at or above {FLOOR_PX} px")

    box_heights, _ = scan(box)
    if any(token.startswith("min-h-") for token, _ in box_heights):
        bad("component box: declares a floor, so the mark became the touch target")
    elif box:
        ok("component box: the mark stays smaller than the touch target")

    if 'data-slot="checkbox-box"' in code and "aria-hidden=\"true\"" in code:
        ok("component: the box is a separate, hidden mark inside the named control")
    else:
        bad("component: the box is not a separate, hidden mark inside the named control")

    if "aria-checked" in code:
        bad("component: declares its own aria-checked, which can disagree with Radix's mixed state")
    else:
        ok("component: leaves aria-checked to Radix, which maps indeterminate to mixed")

    check_glyph = "group-data-[state=checked]/indicator:block" in tokens
    dash_glyph = "group-data-[state=indeterminate]/indicator:block" in tokens
    if check_glyph and dash_glyph and code.count("<svg") >= 2:
        ok("component: indeterminate draws a dash, not the check mark")
    else:
        bad("component: the indeterminate state shares the check mark")


def check_artboard(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    html = path.read_text(encoding="utf-8")
    body = section(html, "checkbox")
    if body is None:
        bad('artboard: no <section class="component-section" id="checkbox">')
        return
    ok("artboard: the #checkbox section exists")

    themes = matrices(body)
    for theme in ("light", "dark"):
        if theme not in themes:
            bad(f"artboard: no {theme} matrix in the section, so one theme is unproven")
            continue
        sample = themes[theme]
        names = re.findall(r'<span class="variant-name">([^<]+)</span>', sample)
        for wanted in SAMPLES:
            if any(wanted in name for name in names):
                ok(f"artboard: the sample «{wanted}» has a name in {theme}")
            else:
                bad(f"artboard: no sample named {wanted} in {theme}")
        controls = len(re.findall(r'role="checkbox"', sample))
        if controls >= 5:
            ok(f"artboard: the {theme} matrix renders {controls} checkbox controls")
        else:
            bad(f"artboard: the {theme} matrix renders {controls} checkbox controls, fewer than the five states")
        if 'aria-checked="mixed"' in sample:
            ok(f'artboard: the mixed sample is announced aria-checked="mixed" in {theme}')
        else:
            bad(f'artboard: no aria-checked="mixed" in {theme}, so mixed reads as unchecked')

    labels = re.findall(r"<label\b[^>]*>", body)
    if not labels:
        bad("artboard: the section renders no label at all")
    for tag in labels:
        target = re.search(r'\bfor="([^"]+)"', tag)
        if not target:
            bad(f"artboard: {tag.strip()} names no control, so the sample is invalid")
        elif f'id="{target.group(1)}"' not in body:
            bad(f'artboard: for="{target.group(1)}" points at no id in the section')
        else:
            ok(f'artboard: for="{target.group(1)}" resolves to a control in the section')

    selectors = rules(styles_of(html))

    row_body = selectors.get(".checkbox-row")
    if row_body is None:
        bad("artboard: no .checkbox-row rule, so the label has no spacing contract")
    else:
        compact = row_body.replace(" ", "")
        gap = re.search(r"gap:([0-9.]+)rem", compact)
        if "display:flex" not in compact or "align-items:center" not in compact:
            bad("artboard .checkbox-row: is not a centred flex row")
        elif gap is None:
            bad("artboard .checkbox-row: declares no gap, so the 8 px separation is unproven")
        else:
            px = round(float(gap.group(1)) * 16)
            if px >= 8:
                ok(f"artboard .checkbox-row: leaves {px} px between the box and its label")
            else:
                bad(f"artboard .checkbox-row: gap {px} px, under the 8 px minimum")

    control_body = selectors.get(".checkbox-control")
    if control_body is None:
        bad("artboard: no .checkbox-control rule, so the 44 px target is unproven")
    else:
        compact = control_body.replace(" ", "")
        widths = re.search(r"min-inline-size:([0-9.]+)rem", compact)
        heights = re.search(r"min-block-size:([0-9.]+)rem", compact)
        if widths is None or heights is None:
            bad("artboard .checkbox-control: declares no minimum size")
        else:
            px = min(round(float(widths.group(1)) * 16), round(float(heights.group(1)) * 16))
            if px >= 44:
                ok(f"artboard .checkbox-control: hit target of {px} px")
            else:
                bad(f"artboard .checkbox-control: hit target {px} px, under the 44 px minimum")

    for selector in (".checkbox-control:focus-visible", ".checkbox-control.is-focused"):
        ring_body = selectors.get(selector)
        if ring_body is None:
            bad(f"artboard: no {selector} rule, so focus is invisible")
        elif "outline:3pxsolidvar(--ring)" in ring_body.replace(" ", ""):
            ok(f"artboard {selector}: draws the 3 px --ring ring")
        else:
            bad(f"artboard {selector}: does not draw the 3 px --ring ring")

    box_rules = (
        (".checkbox-box", ("border-radius:var(--radius-sm)", "the box takes --radius-sm"),
         ("border:1pxsolidvar(--input)", "the box boundary is --input"),
         ("background:var(--background)", "the unchecked surface is --background"),
         ("color:var(--primary-foreground)", "the glyph is --primary-foreground")),
        ('.checkbox-control[aria-checked="true"] .checkbox-box',
         ("background:var(--primary)", "checked fills with --primary"),
         ("border-color:var(--primary)", "checked borders with --primary")),
        ('.checkbox-control[aria-checked="mixed"] .checkbox-box',
         ("background:var(--primary)", "mixed fills with --primary"),
         ("border-color:var(--primary)", "mixed borders with --primary")),
        (".checkbox-control:disabled .checkbox-box",
         ("background:var(--muted)", "disabled uses the --muted surface"),
         ("color:var(--muted-foreground)", "disabled glyph is --muted-foreground")),
    )
    for selector, *expectations in box_rules:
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

    icon_body = selectors.get(".checkbox-icon")
    if icon_body is not None and "display:none" in icon_body.replace(" ", ""):
        ok("artboard .checkbox-icon: glyphs stay hidden until the state shows one")
    else:
        bad("artboard .checkbox-icon: does not hide the glyphs by default")
    for selector, shown, missing in (
        (
            '.checkbox-control[aria-checked="true"] .checkbox-icon-check',
            "the checked state shows the check mark",
            "the checked state does not show the check mark",
        ),
        (
            '.checkbox-control[aria-checked="mixed"] .checkbox-icon-dash',
            "the mixed state shows the dash",
            "the mixed state does not show the dash",
        ),
    ):
        found = selectors.get(selector)
        if found is not None and "display:block" in found.replace(" ", ""):
            ok(f"artboard {selector}: {shown}")
        else:
            bad(f"artboard {selector}: {missing}")


def main(argv: list[str]) -> int:
    component = Path(argv[1]) if len(argv) > 1 else DEFAULT_COMPONENT
    artboard = Path(argv[2]) if len(argv) > 2 else DEFAULT_ARTBOARD
    check_component(component)
    check_artboard(artboard)
    if failures:
        print(f"\nRESULT: {len(failures)} failure(s) out of {checks} checks")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print(f"\nRESULT: all {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
