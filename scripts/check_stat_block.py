#!/usr/bin/env python3
"""Contract check for the StatBlock block (V01-20).

Read-only. Verifies `registry/blocks/stat-block/stat-block.tsx`, its artboard
section `#stat-block`, the artboard CSS, `design/system.md` and
`docs/blocks/stat-block.md`:

1. The block carries the two reference variants (stat-block-l and -r) through
   `align` and `data-align`, and the grid runs one, two, three columns at
   base, `md` and `lg`.
2. The figure is `--text-7xl` with `--font-display`, the label is `--text-sm`
   with `--tracking-wide`, and the top rule paints `--primary`.
3. No loose pixel sizes, no counting animation, no number formatting and no
   external resources.
4. A long figure (`+12.000`) cannot overflow its cell: `min-w-0` on the cell
   and `break-words` on the label.
5. The artboard shows left and right in one, two and three columns, in both
   themes, with the long figure, and the eyebrow order still rises.
6. The sheet and the block doc map `.stat-block-l` and `.stat-block-r` and
   name every token the block consumes.

Exit code 0 only when all pass. Run: python3 scripts/check_stat_block.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import artboard_css  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "registry" / "blocks" / "stat-block" / "stat-block.tsx"
TOKENS = ROOT / "preset" / "tokens.css"
ARTBOARD = ROOT / "design" / "system.html"
SHEET = ROOT / "design" / "system.md"
DOC = ROOT / "docs" / "blocks" / "stat-block.md"

TOKEN_NAMES = [
    "--text-7xl",
    "--font-display",
    "--text-sm",
    "--tracking-wide",
    "--primary",
    "--space-grid-gutter",
    "--space-card-stack",
    "--space-control-y",
    "--foreground",
]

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


def strip_comments(source: str) -> str:
    return re.sub(r"/\*.*?\*/", "", source, flags=re.S)


def main() -> int:
    code = strip_comments(COMPONENT.read_text())
    tokens = TOKENS.read_text()
    html = ARTBOARD.read_text()
    styles = artboard_css.styles_of(html)
    rules = artboard_css.rules(styles)
    sheet = SHEET.read_text()
    doc = DOC.read_text()

    # 1. Component shape
    print("1. Component shape")
    check("data-slot=\"stat-block\"" in code, "the root carries data-slot=\"stat-block\"",
          "the root must carry data-slot=\"stat-block\"")
    check("export function StatBlock" in code, "StatBlock is a named export",
          "StatBlock must be a named export")
    check("export type StatBlockItem" in code and "value: string" in code and "label: string" in code,
          "StatBlockItem declares value and label as text",
          "StatBlockItem must declare value and label as text")
    check(re.search(r"items:\s*StatBlockItem\[\]", code) is not None,
          "items is required in StatBlockProps", "StatBlockProps must require items")
    check(re.search(r"align\?:\s*StatBlockAlign", code) is not None,
          "align is optional", "align must be optional")
    check("export const statValueClasses" in code and "export const statLabelClasses" in code
          and "export const statCellClasses" in code,
          "the three cell classes are exported",
          "statValueClasses, statLabelClasses and statCellClasses must be exported")
    check("align?: StatBlockAlign" in code and '"left"' in code and '"right"' in code,
          "the two align values are left and right",
          "align must accept left and right")

    # 2. Variants and grid
    print("2. Variants and grid")
    check("data-align={align}" in code, "the root exposes data-align",
          "the root must expose data-align")
    check('left: "text-left"' in code and 'right: "text-right"' in code,
          "the two variants follow the grid edge",
          "alignClasses must map left to text-left and right to text-right")
    check("md:grid-cols-2" in code, "the grid opens to two columns at md",
          "the grid must use md:grid-cols-2")
    check("lg:grid-cols-3" in code, "the grid opens to three columns at lg",
          "the grid must use lg:grid-cols-3")
    check("grid-cols-1" in code, "the base grid is one column",
          "the grid must use grid-cols-1")
    check("gap-[var(--space-grid-gutter)]" in code,
          "the grid gap uses --space-grid-gutter",
          "the grid gap must use var(--space-grid-gutter)")

    # 3. Tokens of figure, label and rule
    print("3. Tokens")
    check("text-[length:var(--text-7xl)]" in code, "the figure is --text-7xl",
          "statValueClasses must use text-[length:var(--text-7xl)]")
    check("font-[family-name:var(--font-display)]" in code,
          "the figure is --font-display",
          "statValueClasses must use font-[family-name:var(--font-display)]")
    check(re.search(r"\btext-sm\b", code) is not None, "the label uses text-sm (--text-sm)",
          "statLabelClasses must use text-sm")
    check(re.search(r"\btracking-wide\b", code) is not None,
          "the label uses tracking-wide (--tracking-wide)",
          "statLabelClasses must use tracking-wide")
    check("border-t" in code and "border-[var(--primary)]" in code,
          "the top rule paints --primary",
          "statCellClasses must use border-t border-[var(--primary)]")
    check("pt-[var(--space-card-stack)]" in code,
          "the cell pads above the figure with --space-card-stack",
          "statCellClasses must use pt-[var(--space-card-stack)]")
    check("mt-[var(--space-control-y)]" in code,
          "the label separates from the figure with --space-control-y",
          "statLabelClasses must use mt-[var(--space-control-y)]")
    for name in ("--text-7xl", "--font-display", "--primary", "--space-grid-gutter",
                 "--space-card-stack", "--space-control-y"):
        check(f"{name}:" in tokens, f"{name} is declared in preset/tokens.css",
              f"{name} must be declared in preset/tokens.css")

    # 4. Exclusions and no loose sizes
    print("4. Exclusions and no loose sizes")
    check(re.search(r"\d+px\b", code) is None, "no loose pixel sizes in the block",
          "the block must not contain loose pixel sizes")
    for banned in ("setInterval", "requestAnimationFrame", "setTimeout"):
        check(banned not in code, f"no counting animation ({banned})",
              f"the block must not use {banned}")
    for banned in ("Intl.NumberFormat", "toLocaleString", "toFixed"):
        check(banned not in code, f"no automatic number formatting ({banned})",
              f"the block must not call {banned}")
    check("data-slot=\"stat-value\"" in code and "item.value" in code,
          "the figure is rendered as given text",
          "the figure must render item.value as text")
    check("http://" not in code and "https://" not in code,
          "no external resources in the block",
          "the block must not reference an external URL")
    check("Card" not in code and "navy" not in code,
          "the navy section stays a Card concern",
          "the block must not paint the navy section background")
    check(re.search(r"^\s*import .* from \"(?!react\"|@/lib/utils\")", code, re.M) is None,
          "imports stay react and @/lib/utils",
          "unexpected imports in the block")

    # 5. Long figure does not overflow
    print("5. Long figure fits the cell in md")
    check("min-w-0" in code, "the cell carries min-w-0",
          "statCellClasses must include min-w-0")
    check("break-words" in code, "the label carries break-words",
          "statLabelClasses must include break-words")

    # 6. Artboard section
    print("6. Artboard section")
    body = artboard_css.section(html, "stat-block")
    check(body is not None, "#stat-block section exists", "#stat-block section is missing")
    body = body or ""
    check('class="eyebrow">20 · Bloques</span>' in body,
          "the section eyebrow reads 20 · Bloques",
          "the #stat-block eyebrow must read 20 · Bloques")
    check("<h2>StatBlock</h2>" in body, "the section heading is StatBlock",
          "the #stat-block heading must be StatBlock")
    matrices = artboard_css.matrices(body)
    check(set(matrices) == {"light", "dark"}, "both themes are shown",
          "#stat-block must show light and dark matrices")
    for theme in ("light", "dark"):
        block = matrices.get(theme, "")
        for density in ("one", "two", "three"):
            check(f"stat-block--{density}" in block,
                  f"{theme} shows the {density}-column density",
                  f"{theme} must show stat-block--{density}")
        check("stat-block--left" in block and "stat-block--right" in block,
              f"{theme} shows the left and right variants",
              f"{theme} must show stat-block--left and stat-block--right")
        check(block.count("stat-block-l") >= 3 and block.count("stat-block-r") >= 3,
              f"{theme} names stat-block-l and stat-block-r",
              f"{theme} must name stat-block-l and stat-block-r")
        check(block.count("+12.000") >= 3,
              f"{theme} repeats the long figure +12.000",
              f"{theme} must show the long figure +12.000")
        check(block.count("stat-value") >= 12 and block.count("stat-label") >= 12,
              f"{theme} renders values and labels",
              f"{theme} must render stat-value and stat-label cells")
    for token in TOKEN_NAMES:
        check(f"<code>{token}</code>" in body, f"the token list names {token}",
              f"the #stat-block token list must name {token}")
    check("min-w-0" in body and "break-words" in body,
          "the artboard hint mentions min-w-0 and break-words",
          "the #stat-block hint must mention min-w-0 and break-words")
    check("Card data-variant=\"navy\"" in body or 'Card data-variant="navy"' in body,
          "the artboard hint points the navy background to Card",
          "the #stat-block hint must point the navy background to Card data-variant=\"navy\"")
    check("conteo" in body and "formateo" in body,
          "the artboard hint excludes counting and formatting",
          "the #stat-block hint must exclude counting and formatting")

    # 7. Eyebrow order
    print("7. Eyebrow order")
    eyebrows = re.findall(r'class="eyebrow">(\d+) · ', html)
    check(eyebrows == [f"{n:02d}" for n in range(1, len(eyebrows) + 1)],
          "the eyebrows rise 01..N without gaps",
          "the eyebrows must rise 01..N without gaps")
    check(len(eyebrows) == 23, "the artboard has 23 eyebrows",
          f"the artboard must have 23 eyebrows (found {len(eyebrows)})")
    check(re.search(r'class="eyebrow">19 · Bloques</span>', html) is not None
          and re.search(r'class="eyebrow">22 · Editorial</span>', html) is not None
          and re.search(r'class="eyebrow">23 · Tema oscuro</span>', html) is not None,
          "the hero, editorial and dark-theme eyebrows keep their order",
          "the later eyebrows must read 19 Bloques, 22 Editorial, 23 Tema oscuro")

    # 8. Artboard CSS
    print("8. Artboard CSS")
    check(".stat-block" in rules and "display:grid" in rules.get(".stat-block", ""),
          ".stat-block is a grid", ".stat-block must be a grid")
    check("gap:var(--space-grid-gutter)" in rules.get(".stat-block", ""),
          ".stat-block gaps with --space-grid-gutter",
          ".stat-block must gap with var(--space-grid-gutter)")
    check("grid-template-columns:1fr" == rules.get(".stat-block--one", "").strip(),
          ".stat-block--one is one column", ".stat-block--one must be one column")
    check("repeat(2,minmax(0,1fr))" in rules.get(".stat-block--two", ""),
          ".stat-block--two is two columns", ".stat-block--two must be two columns")
    check("repeat(3,minmax(0,1fr))" in rules.get(".stat-block--three", ""),
          ".stat-block--three is three columns", ".stat-block--three must be three columns")
    check("text-align:right" in rules.get(".stat-block--right .stat", ""),
          ".stat-block--right right-aligns the cell",
          ".stat-block--right .stat must right-align")
    check("text-align:left" in rules.get(".stat-block--left .stat", ""),
          ".stat-block--left left-aligns the cell",
          ".stat-block--left .stat must left-align")
    cell = rules.get(".stat", "")
    check("border-block-start:1px solid var(--primary)" in cell,
          ".stat draws the top rule in --primary",
          ".stat must draw border-block-start:1px solid var(--primary)")
    check("padding-block-start:var(--space-card-stack)" in cell,
          ".stat pads with --space-card-stack",
          ".stat must pad block-start with var(--space-card-stack)")
    check("min-inline-size:0" in cell, ".stat cannot overflow its cell",
          ".stat must declare min-inline-size:0")
    value = rules.get(".stat-value", "")
    check("font-family:var(--font-display)" in value and "font-size:var(--text-7xl)" in value,
          ".stat-value uses --font-display and --text-7xl",
          ".stat-value must use var(--font-display) and var(--text-7xl)")
    label = rules.get(".stat-label", "")
    check("font-size:var(--text-sm)" in label and "letter-spacing:var(--tracking-wide)" in label,
          ".stat-label uses --text-sm and --tracking-wide",
          ".stat-label must use var(--text-sm) and var(--tracking-wide)")
    check("overflow-wrap:anywhere" in label, ".stat-label breaks a long word",
          ".stat-label must declare overflow-wrap:anywhere")
    check(".stat-block--two,.stat-block--three{grid-template-columns:1fr}" in styles,
          "the narrow viewport stacks the two- and three-column samples",
          "the media query must stack .stat-block--two and .stat-block--three")
    loose = re.findall(r"(?<![\w-])\d+px\b", body)
    check(not loose, "the #stat-block section adds no loose pixel size",
          f"the #stat-block section has loose pixel sizes: {sorted(set(loose))}")

    # 9. Sheet and doc
    print("9. Sheet and doc")
    bullet = next((line for line in sheet.splitlines() if line.startswith("- StatBlock:")), "")
    check(bool(bullet), "design/system.md has a StatBlock rule",
          "design/system.md needs a StatBlock rule")
    for needle in ("stat-block-l", "stat-block-r", "md:grid-cols-2", "lg:grid-cols-3",
                   "--text-7xl", "--font-display", "--tracking-wide", "--primary",
                   "min-w-0", "break-words", "+12.000", "Card data-variant=\"navy\""):
        check(needle in bullet, f"the sheet rule names {needle}",
              f"the sheet rule must name {needle}")
    check("Sin animación de conteo" in bullet, "the sheet rule excludes counting",
          "the sheet rule must exclude counting")
    check("StatBlock" in doc and "docs/blocks/stat-block.md" not in doc[:0],
          "the block doc exists", "docs/blocks/stat-block.md is missing")
    for needle in (".stat-block-l", ".stat-block-r", "align=\"left\"", "align=\"right\""):
        check(needle in doc, f"the doc maps {needle}", f"the doc must map {needle}")
    for token in TOKEN_NAMES:
        check(token in doc, f"the doc lists {token}", f"the doc must list {token}")
    for needle in ("+12.000", "min-w-0", "break-words", "píxeles sueltos", "conteo"):
        check(needle in doc.lower() or needle in doc,
              f"the doc explains {needle}", f"the doc must explain {needle}")

    if failures:
        print(f"\nRESULT: {len(failures)} check(s) failed out of {checks}")
        for failure in failures:
            print(f"  - {failure}")
    else:
        print(f"\nRESULT: all {checks} checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
