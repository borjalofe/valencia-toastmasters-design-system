#!/usr/bin/env python3
"""Input contract: the boundary token, the four states and the 44 px floor.

The component declares its states with Tailwind classes and the artboard mirrors
them in plain CSS. Nothing here renders a page: the check reads the declarations,
so a border on `--border` or a lost focus ring fails before anyone opens the
artboard. The rendered proof remains `design/system.html` in a browser.

Rules:
  1. The boundary is `--input`: `border-input` present, `border-border` absent.
     `--border` is decorative and does not reach 3:1 against the page.
  2. The surface is `--background`, the placeholder `--muted-foreground`.
  3. Focus is one ring: `outline-3`, `outline-offset-2`, `outline-ring`, and
     nothing in the component turns the outline off.
  4. `aria-invalid` changes the border to `--destructive` and nothing else.
  5. `disabled` uses `--muted` for the surface and `--muted-foreground` for the
     text, which is the pair the token sheet measures.
  6. The floor is `min-h` at 44 px or more, with no fixed height and no utility
     that clips text: the field must grow with a long value, not truncate it.

Usage: check_input.py [component.tsx] [artboard.html]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from control_height import FLOOR_PX, scan

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENT = ROOT / "registry" / "ui" / "input.tsx"
DEFAULT_ARTBOARD = ROOT / "design" / "system.html"

REQUIRED = (
    ("border-input", "the rest border is --input, never --border"),
    ("bg-background", "the field surface is --background"),
    ("text-base", "the text size is --text-base, the size the floor was set for"),
    ("placeholder:text-muted-foreground", "the placeholder is --muted-foreground"),
    ("focus-visible:outline-3", "focus draws a 3 px ring"),
    ("focus-visible:outline-offset-2", "the ring sits 2 px off the border box"),
    ("focus-visible:outline-ring", "the ring uses --ring"),
    ("aria-invalid:border-destructive", "invalid moves the border to --destructive"),
    ("disabled:bg-muted", "disabled uses the --muted surface"),
    ("disabled:text-muted-foreground", "disabled text is --muted-foreground on --muted"),
)
FORBIDDEN = (
    ("border-border", "the border must not come from --border, which fails 3:1"),
    ("outline-none", "the outline must never be switched off"),
    ("outline-0", "the outline must never be switched off"),
    ("truncate", "the value must wrap, not truncate"),
    ("line-clamp", "the value must wrap, not clamp"),
    ("overflow-hidden", "a hidden overflow clips the value"),
    ("whitespace-nowrap", "nowrap forces the value onto one clipped line"),
)
STATES = ("reposo", "foco", "inválido", "deshabilitado")
STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')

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


def class_string(source: str) -> str:
    """The class literals of the component, joined into one searchable string."""
    return " ".join(STRING.findall(source))


def check_component(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    classes = class_string(path.read_text(encoding="utf-8"))
    tokens = classes.split()

    for token, reason in REQUIRED:
        if token in tokens:
            ok(f"component: {token} — {reason}")
        else:
            bad(f"component: no {token} — {reason}")

    for token, reason in FORBIDDEN:
        offenders = [entry for entry in tokens if entry.split(":")[-1].startswith(token)]
        if offenders:
            bad(f"component: {', '.join(offenders)} — {reason}")
        else:
            ok(f"component: no {token} — {reason}")

    heights, problems = scan(classes)
    for problem in problems:
        bad(f"component: {problem}")
    fixed = [value for token, value in heights if not token.startswith("min-h-")]
    floors = [value for token, value in heights if token.startswith("min-h-")]
    if fixed:
        bad(f"component: fixes {min(fixed)} px of height, so a long value would be clipped")
    else:
        ok("component: no fixed height, only a floor")
    if not floors:
        bad(f"component: declares no floor, so {FLOOR_PX} px is unproven")
    elif min(floors) < FLOOR_PX:
        bad(f"component: floor {min(floors)} px, under the {FLOOR_PX} px minimum")
    else:
        ok(f"component: floor of {max(floors)} px, at or above {FLOOR_PX} px")


def rules(styles: str) -> dict[str, str]:
    """Every selector of the sheet mapped to its declarations.

    Grouped selectors count one by one: `.input:focus-visible,.input.is-focused`
    has to answer for both, or the twin sample would look undocumented.
    """
    found: dict[str, str] = {}
    for match in re.finditer(r"^\s*([^{}\n][^{}]*?)\s*\{([^}]*)\}", styles, re.M):
        for selector in match.group(1).split(","):
            found.setdefault(selector.strip(), match.group(2))
    return found


def check_artboard(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    html = path.read_text(encoding="utf-8")
    if re.search(r'<section class="component-section" id="input">', html):
        ok("artboard: the #input section exists")
    else:
        bad('artboard: no <section class="component-section" id="input">')

    names = re.findall(r'<span class="variant-name">([^<]+)</span>', html)
    for state in STATES:
        if any(state in name for name in names):
            ok(f"artboard: the {state} state has a name")
        else:
            bad(f"artboard: no sample named {state}")

    styles = html.split("<style>", 1)[-1].split("</style>", 1)[0]
    selectors = rules(styles)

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
