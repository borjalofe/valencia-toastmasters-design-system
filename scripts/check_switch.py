#!/usr/bin/env python3
"""Switch contract: the state reaches the ear, the eye, and the track.

Radix owns the state. The root is a `role="switch"` button, so `aria-checked`
is announced as on or off; the component must not declare a second copy of it
and must not compete with the space and enter keys.

The thumb carries the state twice: it moves and it changes fill, so a reader
who cannot see colour still sees the position. Contrast of the thumb against
the track is measured by `scripts/verify_tokens.py` in both themes, and this
checker proves those pairs are declared there.

Rules:
  1. The primitives are Radix `Root` and `Thumb`; the component declares no
     `aria-checked` and no key handler of its own.
  2. The switch type requires a name, and omits the loose props it replaces.
  3. The root is the 44 px target; the track sits inside it with no floor in
     the track itself and no fixed height in the root.
  4. The track is `--primary` when on and `--brand-surface-500` when off; the
     thumb is `--primary-foreground` when on and `--brand-ink-900` when off,
     which clears 3:1 in both themes, and it travels when checked.
  5. Disabled is the `--muted` / `--muted-foreground` pair, never opacity;
     focus is one `--ring` ring; `border-border` and `outline-none` are absent.
  6. The artboard ships four samples per theme, each named through an
     `aria-labelledby` that resolves, with every switch labelled by `for`.
  7. `verify_tokens.py` declares the four thumb pairs, and there is no
     checkbox or card in the component: the switch is not a form checkbox and
     not a selectable card.
  8. The section CSS states the 44 px target, the track box, the thumb box,
     the travel, the ring and both disabled fills.

Usage: check_switch.py [component.tsx] [artboard.html]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from artboard_css import matrices, rules, section, styles_of
from control_height import FLOOR_PX, scan
from field_contract import class_string

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENT = ROOT / "registry" / "ui" / "switch.tsx"
DEFAULT_ARTBOARD = ROOT / "design" / "system.html"
VERIFY_TOKENS = ROOT / "scripts" / "verify_tokens.py"

REQUIRED_ROOT = (
    ("min-h-11", "the hit target clears the 44 px touch floor"),
    ("min-w-11", "the target is 44 px wide too, not a thin strip"),
    ("focus-visible:outline-3", "focus draws a 3 px ring"),
    ("focus-visible:outline-offset-2", "the ring sits 2 px off the control"),
    ("focus-visible:outline-ring", "the ring uses --ring"),
    ("disabled:cursor-not-allowed", "a disabled switch does not pretend to be clickable"),
)
REQUIRED_TRACK = (
    ("h-6", "the track is 24 px tall"),
    ("w-10", "the track is 40 px wide"),
    ("rounded-full", "the track is a pill"),
    ("p-1", "the thumb keeps 4 px of inset"),
    ("bg-[var(--brand-surface-500)]", "the off track is --brand-surface-500"),
    ("group-data-[state=checked]:bg-primary", "the on track is --primary"),
    ("group-data-[disabled]:bg-muted", "disabled uses the --muted surface"),
)
REQUIRED_THUMB = (
    ("size-4", "the thumb is 16 px inside a 24 px track"),
    ("rounded-full", "the thumb is round"),
    ("bg-[var(--brand-ink-900)]", "the off thumb is ink, dark in both themes"),
    ("group-data-[state=checked]:translate-x-4", "the thumb travels 16 px when on"),
    ("group-data-[state=checked]:bg-primary-foreground", "the on thumb follows the track"),
    ("group-data-[disabled]:bg-muted-foreground", "disabled thumb is --muted-foreground"),
)
FORBIDDEN = (
    ("border-border", "the border must not come from --border, which fails 3:1"),
    ("outline-none", "the outline must never be switched off"),
    ("outline-0", "the outline must never be switched off"),
    ("opacity", "disabled is the muted pair, never transparency"),
)
SAMPLES = ("encendido", "apagado", "foco", "deshabilitado")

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
    match = re.search(rf'const {name} = ("[^"]*")', source)
    return match.group(1) if match else ""


def check_component(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    source = path.read_text(encoding="utf-8")
    code = re.sub(r"/\*.*?\*/", "", source, flags=re.S)
    root = block_of(source, "switchClasses")
    track = block_of(source, "switchTrackClasses")
    thumb = block_of(source, "switchThumbClasses")
    tokens = class_string(source).split()

    if re.search(r'from "@radix-ui/react-switch"', source):
        ok("component: imports the Radix switch primitive")
    else:
        bad("component: no @radix-ui/react-switch import")

    for primitive in ("SwitchPrimitive.Root", "SwitchPrimitive.Thumb"):
        if primitive in code:
            ok(f"component: renders {primitive}")
        else:
            bad(f"component: does not render {primitive}")

    if "aria-checked" in code:
        bad("component: declares aria-checked, a second source of truth next to Radix")
    else:
        ok("component: leaves aria-checked to Radix, which announces on and off")

    if re.search(r"\bon(KeyDown|KeyUp|KeyPress)\b", code):
        bad("component: declares its own key handler, which competes with Radix")
    else:
        ok("component: leaves space and enter to Radix")

    if '"aria-labelledby": string' in code and '"aria-label": string' in code and "Omit<" in code:
        ok("component: the switch type requires a name")
    else:
        bad("component: the switch type does not require a name")

    if re.search(r"checkbox|Checkbox", code):
        bad("component: reaches for a checkbox, which is a form control, not a switch")
    else:
        ok("component: uses no checkbox, so a submit form keeps its checkboxes")

    if re.search(r"\bCard\b|cardClasses", code):
        bad("component: renders a card, which is a selectable surface and not a switch")
    else:
        ok("component: renders no card variant")

    for name, scope, required in (
        ("root", root, REQUIRED_ROOT),
        ("track", track, REQUIRED_TRACK),
        ("thumb", thumb, REQUIRED_THUMB),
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

    track_heights, _ = scan(track)
    if any(token.startswith("min-h-") for token, _ in track_heights):
        bad("component track: declares a floor, so the track became the touch target")
    elif track:
        ok("component track: the pill stays smaller than the touch target")

    if 'data-slot="switch-track"' in code and 'aria-hidden="true"' in code:
        ok("component: the track is a separate, hidden element inside the named root")
    else:
        bad("component: the track is not a separate, hidden element inside the named root")

    if 'data-slot="switch-thumb"' in code:
        ok("component: the thumb is its own element so it can travel")
    else:
        bad("component: no switch-thumb element to host the thumb")


def stanzas_of(sample: str) -> list[str]:
    """Each switch row of one matrix, cut only at the next row."""
    parts = sample.split('<div class="switch-row"')[1:]
    return [re.split(r'<div class="switch-row"', part)[0] for part in parts]


def check_artboard(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    html = path.read_text(encoding="utf-8")
    body = section(html, "switch")
    if body is None:
        bad('artboard: no <section class="component-section" id="switch">')
        return
    ok("artboard: the #switch section exists")

    if "checkbox" in body.lower() and "formulario" not in body.lower():
        bad("artboard: the section reads as a checkbox replacement, which the issue excludes")
    else:
        ok("artboard: the section does not present the switch as a form checkbox")

    themes = matrices(body)
    for theme in ("light", "dark"):
        if theme not in themes:
            bad(f"artboard: no {theme} matrix in the section, so one theme is unproven")
            continue
        sample = themes[theme]
        names = re.findall(r'<span class="variant-name">([^<]+)</span>', sample)
        for wanted in SAMPLES:
            if any(wanted in name.lower() for name in names):
                ok(f"artboard: the sample «{wanted}» has a name in {theme}")
            else:
                bad(f"artboard: no sample named {wanted} in {theme}")

        rooted = sample.count('role="switch"')
        if rooted == 4:
            ok(f"artboard: the {theme} matrix renders {rooted} switches")
        else:
            bad(f"artboard: the {theme} matrix renders {rooted} switches, wanted 4")

        switches = stanzas_of(sample)
        seen: set[str] = set()
        for index, stanza in enumerate(switches, start=1):
            label = f"{theme} switch {index}"
            tag = re.search(r'<button\b[^>]*\bswitch-control[^>]*>', stanza)
            if tag is None:
                bad(f"artboard {label}: no switch control")
                continue
            tag = tag.group(0)
            if 'role="switch"' not in tag:
                bad(f"artboard {label}: the control is not a role=\"switch\"")
            checked = re.search(r'aria-checked="(true|false)"', tag)
            if checked is None:
                bad(f"artboard {label}: declares no aria-checked, so the state is unannounced")
            else:
                seen.add("on" if checked.group(1) == "true" else "off")

            switch_id = re.search(r'id="([^"]+)"', tag)
            if switch_id is None:
                bad(f"artboard {label}: the switch has no id")
                continue
            switch_id = switch_id.group(1)

            named = re.search(r'aria-labelledby="([^"]+)"', tag)
            target = re.search(rf'<label\b[^>]*\bid="{re.escape(named.group(1))}"', stanza) if named else None
            if not named:
                bad(f"artboard {label}: no aria-labelledby, so the switch has no name")
            elif target is None:
                bad(f"artboard {label}: aria-labelledby=\"{named.group(1)}\" names no label in the row")
            else:
                ok(f"artboard {label}: aria-labelledby=\"{named.group(1)}\" resolves to its label")

            bound = re.search(r'<label\b[^>]*\bfor="([^"]+)"', stanza)
            if bound is None or bound.group(1) != switch_id:
                bad(f"artboard {label}: the label does not point at {switch_id}")
            else:
                ok(f"artboard {label}: the label points at {switch_id}")

            track = re.search(r'<span\b[^>]*\bswitch-track\b[^>]*>', stanza)
            thumb = re.search(r'<span\b[^>]*\bswitch-thumb\b[^>]*>', stanza)
            if track is None or 'aria-hidden="true"' not in track.group(0):
                bad(f"artboard {label}: the track is missing or not hidden")
            else:
                ok(f"artboard {label}: the track is hidden and carries no name of its own")
            if thumb is None:
                bad(f"artboard {label}: no thumb inside the track")
            elif track is not None and stanza.index('<span class="switch-thumb"') < stanza.index('class="switch-track"'):
                bad(f"artboard {label}: the thumb sits outside its track")
            else:
                ok(f"artboard {label}: the thumb sits inside the track")

            if re.search(r'class="[^"]*is-focused', tag):
                seen.add("focused")
            if re.search(r"\sdisabled(?=[\s>])", tag):
                seen.add("disabled")

        for state in ("on", "off", "focused", "disabled"):
            if state in seen:
                ok(f"artboard: the {theme} matrix shows the {state} state")
            else:
                bad(f"artboard: the {theme} matrix does not show the {state} state")

    selectors = rules(styles_of(html))

    row_body = selectors.get(".switch-row")
    if row_body is None:
        bad("artboard: no .switch-row rule, so the label has no spacing contract")
    else:
        compact = row_body.replace(" ", "")
        gap = re.search(r"gap:([0-9.]+)rem", compact)
        if "display:flex" not in compact or "align-items:center" not in compact:
            bad("artboard .switch-row: is not a centred flex row")
        elif gap is None:
            bad("artboard .switch-row: declares no gap, so the 8 px separation is unproven")
        else:
            px = round(float(gap.group(1)) * 16)
            if px >= 8:
                ok(f"artboard .switch-row: leaves {px} px between the switch and its label")
            else:
                bad(f"artboard .switch-row: gap {px} px, under the 8 px minimum")

    control_body = selectors.get(".switch-control")
    if control_body is None:
        bad("artboard: no .switch-control rule, so the 44 px target is unproven")
    else:
        compact = control_body.replace(" ", "")
        widths = re.search(r"min-inline-size:([0-9.]+)rem", compact)
        heights = re.search(r"min-block-size:([0-9.]+)rem", compact)
        if widths is None or heights is None:
            bad("artboard .switch-control: declares no minimum size")
        else:
            px = min(round(float(widths.group(1)) * 16), round(float(heights.group(1)) * 16))
            if px >= 44:
                ok(f"artboard .switch-control: hit target of {px} px")
            else:
                bad(f"artboard .switch-control: hit target {px} px, under the 44 px minimum")

    for selector in (".switch-control:focus-visible", ".switch-control.is-focused"):
        ring_body = selectors.get(selector)
        if ring_body is None:
            bad(f"artboard: no {selector} rule, so focus is invisible")
        elif "outline:3pxsolidvar(--ring)" in ring_body.replace(" ", ""):
            ok(f"artboard {selector}: draws the 3 px --ring ring")
        else:
            bad(f"artboard {selector}: does not draw the 3 px --ring ring")

    track_rules = (
        (".switch-track", ("inline-size:2.5rem", "block-size:1.5rem", "border-radius:9999px",
                           "background:var(--brand-surface-500)")),
        ('.switch-control[aria-checked="true"] .switch-track', ("background:var(--primary)",)),
        (".switch-control:disabled .switch-track", ("background:var(--muted)",)),
    )
    for selector, expectations in track_rules:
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

    thumb_rules = (
        (".switch-thumb", ("inline-size:1rem", "block-size:1rem", "border-radius:50%",
                           "background:var(--brand-ink-900)")),
        ('.switch-control[aria-checked="true"] .switch-thumb',
         ("transform:translateX(1rem)", "background:var(--primary-foreground)")),
        (".switch-control:disabled .switch-thumb", ("background:var(--muted-foreground)",)),
    )
    for selector, expectations in thumb_rules:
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


def check_pairs() -> None:
    if not VERIFY_TOKENS.exists():
        bad("tokens: scripts/verify_tokens.py does not exist, so thumb contrast is unmeasured")
        return
    source = VERIFY_TOKENS.read_text(encoding="utf-8")
    pairs = (
        ('("switch thumb on checked track", "primary-foreground", "primary", 3.0)',
         "the light on thumb is measured against its track"),
        ('("switch thumb on off track", "brand-ink-900", "brand-surface-500", 3.0)',
         "the light off thumb is measured against its track"),
        ('("dark switch thumb on checked track", "primary-foreground", "primary", 3.0)',
         "the dark on thumb is measured against its track"),
        ('("dark switch thumb on off track", "brand-ink-900", "brand-surface-500", 3.0)',
         "the dark off thumb is measured against its track"),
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
    check_pairs()
    if failures:
        print(f"\nRESULT: {len(failures)} failure(s) out of {checks} checks")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print(f"\nRESULT: all {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
