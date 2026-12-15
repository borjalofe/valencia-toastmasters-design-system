#!/usr/bin/env python3
"""Radio group contract: one name, one Tab stop, arrows that stay in step.

Radix owns the keyboard, and the component must not compete with it: a local
key handler would move the choice and the focus by two different paths. The
accessible name is not a recommendation either: a group of circles with no name
tells a reader nothing about what is being chosen, so the type requires
`aria-label` or `aria-labelledby` and the artboard resolves the same rule.

Rules:
  1. The primitives are Radix `Root` and `Item`; the component declares no key
     handler of its own.
  2. The group type requires a name, and omits the loose props it replaces.
  3. The item is the 44 px target that holds the 18 px circle; the mark has no
     floor and the root has no fixed height.
  4. The circle is `--input` on `--background`, `--primary` when chosen and the
     `--muted` / `--muted-foreground` pair when disabled, never opacity.
  5. Focus is one `--ring` ring; `border-border` and `outline-none` are absent.
  6. The artboard ships four samples per theme and names every group through an
     `aria-labelledby` that resolves inside the group, with every item label
     resolving to an id in the same group.
  7. One Tab stop per group: the checked option is the only `tabindex="0"`, or
     the first when nothing is checked.
  8. The section CSS states the 44 px target, the 8 px row gap, the ring, the
     circle boundary, the chosen boundary, the dot and the disabled pair.

Usage: check_radio_group.py [component.tsx] [artboard.html]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from artboard_css import matrices, rules, section, styles_of
from control_height import FLOOR_PX, scan
from field_contract import class_string

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENT = ROOT / "registry" / "ui" / "radio-group.tsx"
DEFAULT_ARTBOARD = ROOT / "design" / "system.html"

REQUIRED_ROOT = (
    ("min-h-11", "the hit target clears the 44 px touch floor"),
    ("min-w-11", "the target is 44 px wide too, not a thin strip"),
    ("focus-visible:outline-3", "focus draws a 3 px ring"),
    ("focus-visible:outline-offset-2", "the ring sits 2 px off the control"),
    ("focus-visible:outline-ring", "the ring uses --ring"),
    ("disabled:cursor-not-allowed", "a disabled item does not pretend to be clickable"),
)
REQUIRED_MARK = (
    ("size-[18px]", "the visible circle stays 18 px, smaller than the target"),
    ("rounded-full", "the mark is a circle, not a square"),
    ("border-input", "the rest boundary is --input, never --border"),
    ("bg-background", "the unchecked surface is --background"),
    ("group-data-[state=checked]:border-primary", "chosen borders with --primary"),
    ("group-data-[disabled]:border-input", "disabled keeps the --input boundary"),
    ("group-data-[disabled]:bg-muted", "disabled uses the --muted surface"),
)
REQUIRED_DOT = (
    ("size-2", "the dot is 8 px inside an 18 px circle"),
    ("rounded-full", "the dot is round"),
    ("bg-primary", "the dot is --primary"),
    ("group-data-[disabled]:bg-muted-foreground", "disabled dot is --muted-foreground"),
)
FORBIDDEN = (
    ("border-border", "the border must not come from --border, which fails 3:1"),
    ("outline-none", "the outline must never be switched off"),
    ("outline-0", "the outline must never be switched off"),
    ("opacity", "disabled is the muted pair, never transparency"),
)
SAMPLES = ("reposo", "elegida", "foco", "deshabilitado")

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
    if match:
        return class_string(match.group(1))
    match = re.search(rf"const {name} = (\"[^\"]*\")", source)
    return match.group(1) if match else ""


def check_component(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    source = path.read_text(encoding="utf-8")
    # Comments explain the contract; they are prose, not declarations, so a rule
    # quoted in a comment must not read as the rule itself.
    code = re.sub(r"/\*.*?\*/", "", source, flags=re.S)
    root = block_of(source, "radioGroupItemClasses")
    mark = block_of(source, "radioItemClasses")
    dot = block_of(source, "radioDotClasses")
    tokens = class_string(source).split()

    if re.search(r'from "@radix-ui/react-radio-group"', source):
        ok("component: imports the Radix radio group primitive")
    else:
        bad("component: no @radix-ui/react-radio-group import")

    for primitive in ("RadioGroupPrimitive.Root", "RadioGroupPrimitive.Item", "RadioGroupPrimitive.Indicator"):
        if primitive in code:
            ok(f"component: renders {primitive}")
        else:
            bad(f"component: does not render {primitive}")

    if re.search(r"\bon(KeyDown|KeyUp|KeyPress)\b", code):
        bad("component: declares its own key handler, which competes with Radix's roving selection")
    else:
        ok("component: leaves the arrow keys to Radix")

    if '"aria-labelledby": string' in code and '"aria-label": string' in code and "Omit<" in code:
        ok("component: the group type requires a name")
    else:
        bad("component: the group type does not require a name")

    for name, scope, required in (
        ("root", root, REQUIRED_ROOT),
        ("mark", mark, REQUIRED_MARK),
        ("dot", dot, REQUIRED_DOT),
    ):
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
    mark_heights, _ = scan(mark)
    if any(token.startswith("min-h-") for token, _ in mark_heights):
        bad("component mark: declares a floor, so the circle became the touch target")
    elif mark:
        ok("component mark: the circle stays smaller than the touch target")

    if 'data-slot="radio-group-mark"' in code and 'aria-hidden="true"' in code:
        ok("component: the circle is a separate, hidden mark inside the named item")
    else:
        bad("component: the circle is not a separate, hidden mark inside the named item")

    if 'data-slot="radio-group-dot"' in code:
        ok("component: the checked dot is its own element")
    else:
        bad("component: no radio-group-dot element to host the checked mark")


def stanzas_of(sample: str) -> list[str]:
    """Each radiogroup of one matrix, cut only at the next group."""
    parts = sample.split('<div class="radio-group"')[1:]
    return [re.split(r'<div class="radio-group"', part)[0] for part in parts]


def check_artboard(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    html = path.read_text(encoding="utf-8")
    body = section(html, "radio-group")
    if body is None:
        bad('artboard: no <section class="component-section" id="radio-group">')
        return
    ok("artboard: the #radio-group section exists")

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

        rooted = sample.count('role="radiogroup"')
        if rooted == 4:
            ok(f"artboard: the {theme} matrix renders {rooted} radio groups")
        else:
            bad(f"artboard: the {theme} matrix renders {rooted} radio groups, wanted 4")

        groups = stanzas_of(sample)
        seen: set[str] = set()
        for index, group in enumerate(groups, start=1):
            label = f"{theme} group {index}"
            attrs = group.split(">")[0]
            named = re.search(r'aria-labelledby="([^"]+)"', attrs)
            span_id = re.search(r'<span class="label" id="([^"]+)"', group)
            if not named:
                bad(f"artboard {label}: no aria-labelledby, so the group has no name")
            elif span_id is None or span_id.group(1) != named.group(1):
                bad(f"artboard {label}: aria-labelledby=\"{named.group(1)}\" names no label inside the group")
            else:
                ok(f"artboard {label}: aria-labelledby=\"{named.group(1)}\" resolves to its label")

            radios = re.findall(r"<button\b[^>]*>", group)
            radios = [tag for tag in radios if 'role="radio"' in tag]
            if not radios:
                bad(f"artboard {label}: renders no radio")
                continue
            ids = set()
            checked_ids = []
            stops: list[tuple[str, str]] = []
            enabled = 0
            for tag in radios:
                radio_id = re.search(r'id="([^"]+)"', tag)
                if radio_id is None:
                    bad(f"artboard {label}: a radio has no id")
                    continue
                ids.add(radio_id.group(1))
                if 'aria-checked="true"' in tag:
                    checked_ids.append(radio_id.group(1))
                stop = re.search(r'tabindex="(-?\d+)"', tag)
                stops.append((radio_id.group(1), stop.group(1) if stop else "missing"))
                if not re.search(r"\sdisabled(?=[\s>])", tag):
                    enabled += 1

            labels = re.findall(r'<label\b[^>]*\bfor="([^"]+)"', group)
            if labels and all(target in ids for target in labels) and len(labels) == len(ids):
                ok(f"artboard {label}: every item label resolves to a radio in the group")
            else:
                dangling = [target for target in labels if target not in ids]
                missing = sorted(ids - set(labels))
                bad(f"artboard {label}: labels for {dangling} point nowhere; radios {missing} have no label")

            tabbable = [radio_id for radio_id, stop in stops if stop == "0"]
            if len(tabbable) != 1:
                bad(f"artboard {label}: {len(tabbable)} radios answer Tab, wanted exactly 1")
            elif checked_ids and tabbable[0] != checked_ids[0]:
                bad(f"artboard {label}: Tab lands on {tabbable[0]} while {checked_ids[0]} is chosen")
            elif not checked_ids and tabbable[0] != stops[0][0]:
                bad(f"artboard {label}: with nothing chosen Tab lands on {tabbable[0]}, not the first option")
            else:
                ok(f"artboard {label}: one Tab stop, on {tabbable[0]}")

            if re.search(r'class="[^"]*is-focused', group):
                seen.add("focused")
            if re.search(r"<button\b[^>]*\sdisabled(?=[\s>])", group):
                seen.add("disabled")
            if checked_ids:
                seen.add("chosen")
            else:
                seen.add("rest")

        for state in ("rest", "chosen", "focused", "disabled"):
            if state in seen:
                ok(f"artboard: the {theme} matrix shows the {state} state")
            else:
                bad(f"artboard: the {theme} matrix does not show the {state} state")

    selectors = rules(styles_of(html))

    group_body = selectors.get(".radio-group")
    if group_body is None or "display:flex" not in group_body.replace(" ", ""):
        bad("artboard: .radio-group is not a flex column")
    else:
        ok("artboard .radio-group: stacks the options in a column")

    row_body = selectors.get(".radio-row")
    if row_body is None:
        bad("artboard: no .radio-row rule, so the label has no spacing contract")
    else:
        compact = row_body.replace(" ", "")
        gap = re.search(r"gap:([0-9.]+)rem", compact)
        if "display:flex" not in compact or "align-items:center" not in compact:
            bad("artboard .radio-row: is not a centred flex row")
        elif gap is None:
            bad("artboard .radio-row: declares no gap, so the 8 px separation is unproven")
        else:
            px = round(float(gap.group(1)) * 16)
            if px >= 8:
                ok(f"artboard .radio-row: leaves {px} px between the circle and its label")
            else:
                bad(f"artboard .radio-row: gap {px} px, under the 8 px minimum")

    control_body = selectors.get(".radio-control")
    if control_body is None:
        bad("artboard: no .radio-control rule, so the 44 px target is unproven")
    else:
        compact = control_body.replace(" ", "")
        widths = re.search(r"min-inline-size:([0-9.]+)rem", compact)
        heights = re.search(r"min-block-size:([0-9.]+)rem", compact)
        if widths is None or heights is None:
            bad("artboard .radio-control: declares no minimum size")
        else:
            px = min(round(float(widths.group(1)) * 16), round(float(heights.group(1)) * 16))
            if px >= 44:
                ok(f"artboard .radio-control: hit target of {px} px")
            else:
                bad(f"artboard .radio-control: hit target {px} px, under the 44 px minimum")

    for selector in (".radio-control:focus-visible", ".radio-control.is-focused"):
        ring_body = selectors.get(selector)
        if ring_body is None:
            bad(f"artboard: no {selector} rule, so focus is invisible")
        elif "outline:3pxsolidvar(--ring)" in ring_body.replace(" ", ""):
            ok(f"artboard {selector}: draws the 3 px --ring ring")
        else:
            bad(f"artboard {selector}: does not draw the 3 px --ring ring")

    mark_rules = (
        (".radio-mark", ("border-radius:50%", "inline-size:1.125rem", "block-size:1.125rem",
                         "border:1pxsolidvar(--input)", "background:var(--background)")),
        ('.radio-control[aria-checked="true"] .radio-mark', ("border-color:var(--primary)",)),
        (".radio-control:disabled .radio-mark", ("border-color:var(--input)", "background:var(--muted)")),
    )
    for selector, expectations in mark_rules:
        found = selectors.get(selector)
        if found is None:
            bad(f"artboard: no {selector} rule")
            continue
        compact = found.replace(" ", "")
        for declared in expectations:
            if declared in compact:
                ok(f"artboard {selector}: declares {declared}")
            else:
                bad(f"artboard {selector}: does not declare {declared}")

    dot_body = selectors.get(".radio-dot")
    if dot_body is None:
        bad("artboard: no .radio-dot rule")
    else:
        compact = dot_body.replace(" ", "")
        for declared, reason in (
            ("display:none", "the dot stays hidden until chosen"),
            ("inline-size:.5rem", "the dot is 8 px"),
            ("border-radius:50%", "the dot is round"),
            ("background:var(--primary)", "the dot is --primary"),
        ):
            if declared in compact:
                ok(f"artboard .radio-dot: {reason}")
            else:
                bad(f"artboard .radio-dot: does not declare {declared}, so {reason} is unproven")

    shown = selectors.get('.radio-control[aria-checked="true"] .radio-dot')
    if shown is not None and "display:block" in shown.replace(" ", ""):
        ok("artboard: the dot shows only when the radio is chosen")
    else:
        bad("artboard: the chosen state does not show the dot")

    muted_dot = selectors.get(".radio-control:disabled .radio-dot")
    if muted_dot is not None and "background:var(--muted-foreground)" in muted_dot.replace(" ", ""):
        ok("artboard: a disabled dot takes --muted-foreground")
    else:
        bad("artboard: a disabled dot keeps --primary")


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
