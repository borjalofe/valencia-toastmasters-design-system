#!/usr/bin/env python3
"""Select contract: a field-shaped trigger, a decorative popup and no second
keyboard model.

The trigger half is the shared field contract in `field_contract.py`, the same
one `input` and `textarea` call, with one substitution: a select shows its
placeholder through Radix's `data-placeholder` attribute, not through the
`placeholder` pseudo-element, so that requirement names the attribute.

The popup is where the rule inverts on purpose. `--border` is decorative and
fails 3:1 against the page, which is why a field may not use it; a panel edge
bounds no control, so `bg-popover` with `border-border` is right there. The
highlighted item is the accent pair: it is what the keyboard moves and what the
eye follows, so the item must not lean on opacity, which would make its contrast
unmeasurable.

Keyboard navigation, `aria-expanded`, typeahead and roving focus belong to the
Radix primitive. A file that declares its own `onKeyDown`, its own
`aria-expanded` or a native `<select>` has two keyboard models, and the second
one is the bug.

Rules:
  1. The trigger satisfies `field_contract`: `--input` boundary, `--ring` focus,
     `--destructive` invalid border, `--muted` disabled pair, a 44 px floor.
  2. The trigger is `w-full`, moves its boundary to `--ring` in the open state
     and declares no size there, so opening the list neither resizes the control
     nor leaves the boundary the documentation promises unpainted.
  3. The popup is `--popover` with the decorative `--border`; the separator is
     `--border` in its own body; the group label is `--muted-foreground` in its
     own body. Its maximum height is the space Radix publishes for the content,
     so the highlighted row stays inside the window, and it scrolls instead of
     clipping.
  4. The item is highlighted with `--accent` / `--accent-foreground`; a disabled
     item drops to `--muted-foreground` and no token uses opacity.
  5. The component adds no key handler, no ARIA expanded state, no `role`, no
     search input, and imports the Radix select, which `package.json` declares.
  6. The artboard section `#select` names the five states in both themes, and its
     rules mirror the component: the field boundary and ring on the trigger, no
     size in the open state, the popover surface, the accent item.

Usage: check_select.py [component.tsx] [artboard.html]
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from artboard_css import matrices, rules, section, styles_of
from control_height import FLOOR_PX, scan
from field_contract import FORBIDDEN, REQUIRED, check_field

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENT = ROOT / "registry" / "ui" / "select.tsx"
DEFAULT_ARTBOARD = ROOT / "design" / "system.html"
PACKAGE = ROOT / "package.json"
STATES = ("cerrado", "abierto", "con grupo", "con ítem deshabilitado", "con valor seleccionado")

# The trigger shows its placeholder through the primitive's data attribute.
TRIGGER_REQUIRED = tuple(
    ("data-[placeholder]:text-muted-foreground", "the placeholder value is --muted-foreground")
    if token == "placeholder:text-muted-foreground"
    else (token, reason)
    for token, reason in REQUIRED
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


def block(source: str, name: str) -> str | None:
    """One class block of the component, from its opening bracket to `.join`."""
    match = re.search(rf"const {name} = \[(.*?)\]\.join\(", source, re.S)
    return match.group(1) if match else None


def body_of(source: str, name: str) -> str | None:
    """One function body, from its opening brace to the brace that closes it."""
    start = re.search(rf"function {re.escape(name)}\s*\(", source)
    if start is None:
        return None
    # The parameters may destructure, so skip to the paren that closes them.
    close_at = start.end() - 1
    depth = 0
    for index in range(start.end() - 1, len(source)):
        if source[index] == "(":
            depth += 1
        elif source[index] == ")":
            depth -= 1
            if depth == 0:
                close_at = index
                break
    open_at = source.find("{", close_at)
    if open_at == -1:
        return None
    depth = 0
    for index in range(open_at, len(source)):
        if source[index] == "{":
            depth += 1
        elif source[index] == "}":
            depth -= 1
            if depth == 0:
                return source[open_at + 1 : index]
    return None


def code_of(source: str) -> str:
    """The source without comments: prose may name a thing the code must not do."""
    without_block = re.sub(r"/\*.*?\*/", "", source, flags=re.S)
    return re.sub(r"(?m)^\s*//.*$", "", without_block)


def check_component(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    source = path.read_text(encoding="utf-8")
    code = code_of(source)

    trigger = block(source, "triggerClasses")
    if trigger is None:
        bad("component: no triggerClasses block to measure")
    else:
        check_field(trigger, "trigger", ok, bad, required=TRIGGER_REQUIRED)

        tokens = re.findall(r'"((?:[^"\\]|\\.)*)"', trigger)
        joined = " ".join(tokens).split()
        if "w-full" in joined:
            ok("trigger: w-full — the trigger takes the width its column gives it")
        else:
            bad("trigger: no w-full — the trigger is sized by its value, so the width is unpredictable")

        resizing = [
            token
            for token in joined
            if token.startswith("data-[state=open]:")
            and token.split(":")[-1].lstrip("-").startswith(
                ("w-", "min-w-", "max-w-", "h-", "min-h-", "max-h-", "size-")
            )
        ]
        if resizing:
            bad(f"trigger: {', '.join(resizing)} — the trigger resizes when the list opens")
        else:
            ok("trigger: no size in the open state — opening does not resize the control")

        if "data-[state=open]:border-ring" in joined:
            ok("trigger: data-[state=open]:border-ring — the open state moves the boundary to --ring")
        else:
            bad("trigger: no data-[state=open]:border-ring — the open trigger keeps its field boundary, not the ring the documentation names")

    content = block(source, "contentClasses")
    if content is None:
        bad("component: no contentClasses block to measure")
    else:
        tokens = " ".join(re.findall(r'"((?:[^"\\]|\\.)*)"', content)).split()
        if "bg-popover" in tokens and "text-popover-foreground" in tokens:
            ok("content: bg-popover + text-popover-foreground — the popup surface is --popover")
        else:
            bad("content: no bg-popover and text-popover-foreground — the popup surface is not --popover")
        if "border-border" in tokens:
            ok("content: border-border — the panel edge is the decorative --border")
        else:
            bad("content: no border-border — a panel edge may use --border, and a field boundary may not")
        if "border-input" in tokens:
            bad("content: border-input — the panel edge borrowed the field boundary token")
        else:
            ok("content: no border-input — the field boundary stays on the trigger")
        if "max-h-[var(--radix-select-content-available-height)]" in tokens:
            ok(
                "content: max-h-[var(--radix-select-content-available-height)] "
                "— the popup never exceeds the space the viewport gives it"
            )
        else:
            bad(
                "content: no max-h-[var(--radix-select-content-available-height)] "
                "— the popup height ignores the space the viewport leaves"
            )
        fixed = [token for token in tokens if re.fullmatch(r"max-h-\d+(\.\d+)?", token)]
        if fixed:
            bad(
                f"content: {', '.join(fixed)} — a fixed maximum ignores the space left by the trigger, "
                "so the highlighted row can fall outside the window"
            )
        else:
            ok("content: no fixed max-h — the popup height follows the space available")
        if "overflow-y-auto" in tokens:
            ok("content: overflow-y-auto — a long list scrolls inside the panel")
        else:
            bad("content: no overflow-y-auto — a list taller than the panel would be clipped")

    item = block(source, "itemClasses")
    if item is None:
        bad("component: no itemClasses block to measure")
    else:
        tokens = " ".join(re.findall(r'"((?:[^"\\]|\\.)*)"', item)).split()
        for token, reason in (
            ("focus:bg-accent", "the highlighted item takes the --accent surface"),
            ("focus:text-accent-foreground", "the highlighted item's text is --accent-foreground"),
            ("data-[disabled]:text-muted-foreground", "a disabled item's text is --muted-foreground"),
            ("data-[disabled]:pointer-events-none", "a disabled item cannot be picked"),
        ):
            if token in tokens:
                ok(f"item: {token} — {reason}")
            else:
                bad(f"item: no {token} — {reason}")
        dimmed = [token for token in tokens if token.split(":")[-1].startswith("opacity-")]
        if dimmed:
            bad(f"item: {', '.join(dimmed)} — opacity makes the item's contrast unmeasurable")
        else:
            ok("item: no opacity — the disabled item is a token, not a transparency")

    for name, token, holder in (
        ("SelectSeparator", "bg-border", "the separator"),
        ("SelectLabel", "text-muted-foreground", "the group label"),
    ):
        body = body_of(code, name)
        if body is None:
            bad(f"component: no {name} function to measure — {holder} is not written here")
            continue
        # A body may take its classes from a block it names: that block is its own.
        for const in re.findall(r"\b(\w+Classes)\b", body):
            classes = block(source, const)
            if classes is None:
                literal = re.search(rf"(?m)^const {re.escape(const)} = (.*)$", source)
                classes = literal.group(1) if literal else None
            if classes is not None:
                body += " " + classes
        tokens = " ".join(re.findall(r'"((?:[^"\\]|\\.)*)"', body)).split()
        if token in tokens:
            ok(f"component: {name} declares {token} — {holder} has its own colour")
        else:
            bad(f"component: {name} does not declare {token} — {holder} has no colour of its own")

    primitives = re.findall(r"SelectPrimitive\.(\w+)", code)
    for part in ("Root", "Trigger", "Value", "Content", "Viewport", "Item", "ItemIndicator", "Group", "Label", "Separator"):
        if part in primitives:
            ok(f"component: SelectPrimitive.{part} — the primitive owns this part")
        else:
            bad(f"component: no SelectPrimitive.{part} — the part was reimplemented by hand")

    for needle, message in (
        ("onKeyDown", "the file declares a key handler, a second keyboard model beside the primitive"),
        ("onKeyUp", "the file declares a key handler, a second keyboard model beside the primitive"),
        ("aria-expanded", "the file sets aria-expanded itself instead of letting the primitive manage it"),
        ("tabIndex", "the file sets its own tab order"),
        ("role=", "the file writes an ARIA role the primitive already provides"),
        ("<input", "the file adds a search input, which this scope excludes"),
        ("<select", "the file renders a native select, which is v0.2 scope"),
    ):
        if needle in code:
            bad(f"component: {needle} — {message}")
        else:
            ok(f"component: no {needle} — {message}")

    if "@radix-ui/react-select" in code:
        ok("component: imports @radix-ui/react-select")
    else:
        bad("component: does not import @radix-ui/react-select — the keyboard model is missing")

    if PACKAGE.exists():
        declared = json.loads(PACKAGE.read_text(encoding="utf-8")).get("dependencies", {})
        if "@radix-ui/react-select" in declared:
            ok(f"package.json: declares @radix-ui/react-select {declared['@radix-ui/react-select']}")
        else:
            bad("package.json: does not declare @radix-ui/react-select, so the import resolves nowhere")
    else:
        bad("package.json does not exist")

    heights, _ = scan(trigger or "")
    for token, value in heights:
        if token.startswith("min-h-"):
            if value < FLOOR_PX:
                bad(f"trigger: floor {value} px, under the {FLOOR_PX} px minimum")
            else:
                ok(f"trigger: floor {value} px, at or above {FLOOR_PX} px")


def check_artboard(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    html = path.read_text(encoding="utf-8")
    if re.search(r'<section class="component-section" id="select">', html):
        ok("artboard: the #select section exists")
    else:
        bad('artboard: no <section class="component-section" id="select">')

    themes = matrices(section(html, "select") or "")
    for theme in ("light", "dark"):
        if theme not in themes:
            bad(f"artboard: no {theme} matrix in the #select section")
            continue
        names = re.findall(r'<span class="variant-name">([^<]+)</span>', themes[theme])
        for state in STATES:
            if any(name.strip() == state for name in names):
                ok(f"artboard: the {state} sample has a name in {theme}")
            else:
                bad(f"artboard: no sample named {state} in {theme}")
        if "class=\"select-trigger\"" in themes[theme] and "class=\"select-panel\"" in themes[theme]:
            ok(f"artboard: the {theme} matrix draws both the trigger and the popup")
        else:
            bad(f"artboard: the {theme} matrix is missing a trigger or a popup")

    selectors = rules(styles_of(html))

    body = selectors.get(".select-trigger")
    if body is None:
        bad("artboard: no .select-trigger rule to measure")
        return
    flat = body.replace(" ", "")

    if "border:1pxsolidvar(--input)" in flat:
        ok("artboard .select-trigger: the boundary is --input")
    else:
        bad("artboard .select-trigger: the boundary is not 1px solid --input")

    if "background:var(--background)" in flat:
        ok("artboard .select-trigger: the surface is --background")
    else:
        bad("artboard .select-trigger: the surface is not --background")

    floor = re.search(r"min-height\s*:\s*(\d+(?:\.\d+)?)(px|rem)", body)
    if not floor:
        bad("artboard .select-trigger: no min-height, so the 44 px floor is unproven")
    else:
        value = round(float(floor.group(1)) * (16 if floor.group(2) == "rem" else 1))
        if value < FLOOR_PX:
            bad(f"artboard .select-trigger: min-height {value} px, under the {FLOOR_PX} px floor")
        else:
            ok(f"artboard .select-trigger: min-height {value} px, at or above {FLOOR_PX} px")

    if re.search(r"(?<![\w-])height\s*:", flat):
        bad("artboard .select-trigger: fixes a height, so a long label clips")
    else:
        ok("artboard .select-trigger: no fixed height, only the floor")

    if "width:100%" in flat:
        ok("artboard .select-trigger: takes the column width")
    else:
        bad("artboard .select-trigger: does not take the column width")

    for selector in (".select-trigger:focus-visible", ".select-trigger.is-focused"):
        body = selectors.get(selector)
        if body is None:
            bad(f"artboard: no {selector} rule, so focus renders nothing")
        else:
            flat = body.replace(" ", "")
            if "outline:3pxsolidvar(--ring)" in flat and "outline-offset:2px" in flat:
                ok(f"artboard {selector}: draws the --ring outline 2 px off the border box")
            else:
                bad(f"artboard {selector}: does not draw the 3 px --ring outline at a 2 px offset")

    body = selectors.get('.select-trigger[aria-invalid="true"]')
    if body is None:
        bad('artboard: no .select-trigger[aria-invalid="true"] rule, so invalid renders nothing')
    else:
        flat = body.replace(" ", "")
        if "border-color:var(--destructive)" in flat:
            ok('artboard .select-trigger[aria-invalid="true"]: border moves to --destructive')
        else:
            bad('artboard .select-trigger[aria-invalid="true"]: does not set border-color to --destructive')
        if "outline" in body:
            bad('artboard .select-trigger[aria-invalid="true"]: touches the outline, so an invalid trigger can lose its ring')
        else:
            ok('artboard .select-trigger[aria-invalid="true"]: leaves the focus ring alone')

    body = selectors.get(".select-trigger:disabled")
    if body is None:
        bad("artboard: no .select-trigger:disabled rule, so the disabled state renders nothing")
    else:
        flat = body.replace(" ", "")
        if "background:var(--muted)" in flat and "color:var(--muted-foreground)" in flat:
            ok("artboard .select-trigger:disabled: uses the --muted pair")
        else:
            bad("artboard .select-trigger:disabled: does not use --muted with --muted-foreground")

    body = selectors.get('.select-trigger[data-state="open"]')
    if body is None:
        bad('artboard: no .select-trigger[data-state="open"] rule, so the open state renders like rest')
    else:
        flat = body.replace(" ", "")
        if re.search(r"(?:^|;)(?:min-)?(?:width|height)\s*:", flat):
            bad('artboard .select-trigger[data-state="open"]: declares a size, so opening moves the form')
        else:
            ok('artboard .select-trigger[data-state="open"]: changes colour only, never size')

    body = selectors.get(".select-panel")
    if body is None:
        bad("artboard: no .select-panel rule to measure")
    else:
        flat = body.replace(" ", "")
        for expected, message in (
            ("background:var(--popover)", "the popup surface is --popover"),
            ("color:var(--popover-foreground)", "the popup text is --popover-foreground"),
            ("border:1pxsolidvar(--border)", "the panel edge is the decorative --border"),
        ):
            if expected in flat:
                ok(f"artboard .select-panel: {message}")
            else:
                bad(f"artboard .select-panel: does not declare that {message}")

    body = selectors.get(".select-item.is-active")
    if body is None:
        bad("artboard: no .select-item.is-active rule, so the keyboard highlight renders nothing")
    else:
        flat = body.replace(" ", "")
        if "background:var(--accent)" in flat and "color:var(--accent-foreground)" in flat:
            ok("artboard .select-item.is-active: uses the --accent pair")
        else:
            bad("artboard .select-item.is-active: does not use --accent with --accent-foreground")

    body = selectors.get('.select-item[aria-disabled="true"]')
    if body is None:
        bad("artboard: no .select-item[aria-disabled=\"true\"] rule, so the disabled item renders like any other")
    else:
        flat = body.replace(" ", "")
        if "color:var(--muted-foreground)" in flat:
            ok("artboard .select-item[aria-disabled=\"true\"]: text drops to --muted-foreground")
        else:
            bad("artboard .select-item[aria-disabled=\"true\"]: does not set the text to --muted-foreground")
        if "opacity" in flat:
            bad("artboard .select-item[aria-disabled=\"true\"]: dims with opacity, so contrast is unmeasurable")
        else:
            ok("artboard .select-item[aria-disabled=\"true\"]: no opacity")

    for selector, expected, message in (
        (".select-label", "color:var(--muted-foreground)", "the group label uses --muted-foreground"),
        (".select-separator", "background:var(--border)", "the separator is the decorative --border"),
    ):
        body = selectors.get(selector)
        if body is None:
            bad(f"artboard: no {selector} rule, so the part renders nothing")
        elif expected in body.replace(" ", ""):
            ok(f"artboard {selector}: {message}")
        else:
            bad(f"artboard {selector}: does not declare that {message}")


def main(argv: list[str]) -> int:
    global PACKAGE
    component = Path(argv[1]) if len(argv) > 1 else DEFAULT_COMPONENT
    artboard = Path(argv[2]) if len(argv) > 2 else DEFAULT_ARTBOARD
    if not component.is_absolute():
        component = Path.cwd() / component
    if not artboard.is_absolute():
        artboard = Path.cwd() / artboard
    PACKAGE = ROOT / "package.json"
    print("Select contract")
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
