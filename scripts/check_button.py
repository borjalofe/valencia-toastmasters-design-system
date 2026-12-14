#!/usr/bin/env python3
"""Button height contract: the 44 px floor, resolved from the classes.

The registry component declares its floor with Tailwind classes and the artboard
mirrors it in plain CSS. Nothing here renders a page: the check resolves the
declared heights, so a 34 px button fails before anyone opens the artboard. The
rendered proof is `design/system.html`, which a human opens in a browser.

Rules:
  1. The eight documented variants exist, and nothing else. An undocumented
     variant would ship without tokens or documentation behind it.
  2. The three documented sizes exist, and nothing else.
  3. Every variant × size pair resolves to a declared height of at least 44 px.
     An unreadable class fails: skipping must never look like passing.
  4. The artboard mirrors the same floor with min-height, never with height.

Usage: check_button.py [component.tsx] [artboard.html]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENT = ROOT / "registry" / "ui" / "button.tsx"
DEFAULT_ARTBOARD = ROOT / "design" / "system.html"

FLOOR_PX = 44
# Tailwind's spacing scale: n is n * 0.25rem, and 1rem is 16px.
STEP_PX = 4
VARIANTS = ("default", "secondary", "tertiary", "info", "highlight", "destructive", "outline", "ghost")
SIZES = ("default", "sm", "lg")

HEIGHT = re.compile(
    r"(min-h-\[[^\]]+\]|h-\[[^\]]+\]|size-\[[^\]]+\]"
    r"|min-h-\d+(?:\.\d+)?|h-\d+(?:\.\d+)?|size-\d+(?:\.\d+)?)"
)
STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')
ENTRY = re.compile(r'([A-Za-z][\w-]*)\s*:\s*"((?:[^"\\]|\\.)*)"', re.S)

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


def to_px(token: str) -> int | None:
    """Resolve one height class to a pixel height, or None when unreadable."""
    if token.startswith("size-"):
        # size-N sets width and height together, so it is a height declaration.
        pass
    arbitrary = re.search(r"\[([^\]]+)\]", token)
    if arbitrary:
        value = arbitrary.group(1).strip()
        match = re.fullmatch(r"(\d+(?:\.\d+)?)(px|rem|em)", value)
        if not match:
            return None
        number = float(match.group(1))
        unit = match.group(2)
        if unit == "px":
            return round(number)
        if unit == "rem":
            return round(number * 16)
        # em depends on the inherited font size, which this check cannot see.
        return None
    numeric = re.search(r"-(\d+(?:\.\d+)?)$", token)
    if not numeric:
        return None
    return round(float(numeric.group(1)) * STEP_PX)


def scan(classes: str) -> tuple[list[tuple[str, int]], list[str]]:
    """Collect the height declarations of one class string.

    Only whole class tokens count: `[&_svg:not([class*='size-'])]:size-4` sizes an
    icon and is not a declaration about the button.
    """
    heights: list[tuple[str, int]] = []
    problems: list[str] = []
    for token in classes.split():
        if not HEIGHT.fullmatch(token):
            continue
        value = to_px(token)
        if value is None:
            problems.append(f"cannot resolve {token}")
            continue
        heights.append((token, value))
    return heights, problems


def brace_block(text: str, start: int) -> str:
    """Return the body of the first {...} block at or after `start`."""
    open_at = text.find("{", start)
    if open_at < 0:
        raise ValueError("no block found")
    depth = 0
    for index in range(open_at, len(text)):
        if text[index] == "{":
            depth += 1
        elif text[index] == "}":
            depth -= 1
            if depth == 0:
                return text[open_at + 1 : index]
    raise ValueError("unbalanced block")


def check_component(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    source = path.read_text(encoding="utf-8")
    if "cva(" not in source:
        bad(f"{path.relative_to(ROOT)}: no cva() call to read")
        return

    calls = source.index("cva(")
    try:
        variants_at = source.index("variants:", calls)
        options_at = source.rfind("{", calls, variants_at)
        base_text = source[calls:options_at]
        variants_body = brace_block(source, variants_at)
        size_at = variants_body.index("size:")
        variant_block = brace_block(variants_body, variants_body.index("variant:"))
        size_block = brace_block(variants_body, size_at)
    except ValueError:
        bad(f"{path.relative_to(ROOT)}: cannot locate the variant and size maps")
        return

    base_classes = " ".join(STRING.findall(base_text))
    base_floors, base_problems = scan(base_classes)
    for problem in base_problems:
        bad(f"base classes: {problem}")

    variants = {name: classes for name, classes in ENTRY.findall(variant_block)}
    sizes = {name: classes for name, classes in ENTRY.findall(size_block)}

    if set(variants) == set(VARIANTS):
        ok(f"variants: the {len(VARIANTS)} documented names, no others")
    else:
        missing = sorted(set(VARIANTS) - set(variants))
        extra = sorted(set(variants) - set(VARIANTS))
        bad(f"variants: missing {missing or 'none'}, undocumented {extra or 'none'}")

    if set(sizes) == set(SIZES):
        ok(f"sizes: {', '.join(SIZES)}")
    else:
        bad(f"sizes: expected {', '.join(SIZES)}, found {', '.join(sorted(sizes)) or 'none'}")

    for variant in VARIANTS:
        if variant not in variants:
            continue
        variant_floors, variant_problems = scan(variants[variant])
        for problem in variant_problems:
            bad(f"variant {variant}: {problem}")
        for size in SIZES:
            if size not in sizes:
                continue
            size_floors, size_problems = scan(sizes[size])
            for problem in size_problems:
                bad(f"size {size}: {problem}")
            declared = base_floors + variant_floors + size_floors
            floors = [value for token, value in declared if token.startswith("min-h-")]
            fixed = [value for token, value in declared if not token.startswith("min-h-")]
            if not declared:
                bad(f"{variant}/{size}: declares no height at all, so no floor is proven")
                continue
            lowest_fixed = min(fixed) if fixed else None
            if lowest_fixed is not None and lowest_fixed < FLOOR_PX:
                bad(f"{variant}/{size}: h-{lowest_fixed // STEP_PX} renders {lowest_fixed} px, under the {FLOOR_PX} px floor")
                continue
            resolved = max([*floors, *fixed]) if (floors or fixed) else 0
            if resolved < FLOOR_PX:
                bad(f"{variant}/{size}: renders {resolved} px, under the {FLOOR_PX} px floor")
            else:
                ok(f"{variant}/{size}: {resolved} px")


def check_artboard(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    styles = path.read_text(encoding="utf-8").split("<style>", 1)[-1].split("</style>", 1)[0]
    for variant in VARIANTS:
        missing = [
            selector
            for selector in (f".btn-{variant}", f".btn-{variant}:hover")
            if not re.search(rf"^\s*{re.escape(selector)}\s*\{{", styles, re.M)
        ]
        if missing:
            bad(f"artboard: no {', '.join(missing)} rule, so the matrix does not render {variant}")
        else:
            ok(f"artboard {variant}: base and hover rules present")
    for selector in (".btn", ".btn-lg", ".btn-sm"):
        rule = re.search(rf"^\s*{re.escape(selector)}\s*\{{([^}}]*)\}}", styles, re.M)
        if not rule:
            bad(f"artboard: no {selector} rule to measure")
            continue
        body = rule.group(1)
        if re.search(r"(?<![\w-])height\s*:", body):
            bad(f"artboard {selector}: uses height, which caps the button under the {FLOOR_PX} px floor")
            continue
        floor = re.search(r"min-height\s*:\s*(\d+(?:\.\d+)?)(px|rem)", body)
        if not floor:
            bad(f"artboard {selector}: no min-height, so the rendered height is unproven")
            continue
        value = round(float(floor.group(1)) * (16 if floor.group(2) == "rem" else 1))
        if value < FLOOR_PX:
            bad(f"artboard {selector}: min-height {value} px, under the {FLOOR_PX} px floor")
        else:
            ok(f"artboard {selector}: min-height {value} px")


def main(argv: list[str]) -> int:
    component = Path(argv[1]) if len(argv) > 1 else DEFAULT_COMPONENT
    artboard = Path(argv[2]) if len(argv) > 2 else DEFAULT_ARTBOARD
    print("Button height contract")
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
