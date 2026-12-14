#!/usr/bin/env python3
"""Label contract: explicit association, a marker in text and a row variant.

A label names a control. When it does not, the field is unnamed for anyone not
looking at the screen, and no amount of proximity fixes it. The check reads the
declarations and the markup: the rendered proof is `design/system.html` in a
browser, and the announcement of the name is proven by a screen reader pass, not
here.

Rules:
  1. Association is explicit: `htmlFor` is a required prop and the element
     renders `htmlFor={htmlFor}`. A label without it names nothing.
  2. The text is `--foreground` at the scale's size and weight.
  3. The required marker never rests on colour alone: a visible `*` hidden from
     assistive technology plus `sr-only` text that says the field is required.
  4. `row` puts the label beside its control and keeps the explicit id.
  5. No floating label and no motion: no transition, animation, transform or
     translate, in the component or in the artboard rules.
  6. The artboard shows the three samples, and every `<label>` of the section
     points at an `id` that exists in that same section.
  7. The artboard ships `.sr-only`, so the alternate text stays hidden for
     sighted readers and is still announced.

Usage: check_label.py [component.tsx] [artboard.html]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from artboard_css import matrices, rules, section, styles_of

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENT = ROOT / "registry" / "ui" / "label.tsx"
DEFAULT_ARTBOARD = ROOT / "design" / "system.html"

REQUIRED = (
    ("text-foreground", "the label text is --foreground"),
    ("text-sm", "the label sits on the scale, not at an invented size"),
    ("font-semibold", "the weight is the scale's, not the browser's default"),
)
FORBIDDEN = (
    ("transition", "a label does not animate"),
    ("duration-", "a label does not animate"),
    ("ease-", "a label does not animate"),
    ("animate-", "a label does not animate"),
    ("translate", "a floating label moves the text away from its control"),
    ("transform", "a transform is how a floating label is built"),
    ("scale-", "a label that changes size is a floating label"),
)
SAMPLES = (
    "label sola",
    "label en fila con checkbox",
    "label con marcador de obligatorio",
)
MOTION = re.compile(r"(?<![\w-])(transition|animation|transform|translate)\s*:")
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


def check_component(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    source = path.read_text(encoding="utf-8")
    classes = " ".join(STRING.findall(source))
    tokens = classes.split()

    if re.search(r"^\s*htmlFor\?:\s*string", source, re.M):
        bad("component: htmlFor is optional, so a label can name nothing")
    elif re.search(r"^\s*htmlFor:\s*string", source, re.M):
        ok("component: htmlFor is a required prop, so proximity is not an option")
    else:
        bad("component: no required htmlFor in the props type")

    if re.search(r"htmlFor=\{htmlFor\}", source):
        ok("component: renders htmlFor={htmlFor}, the association reaches the DOM")
    else:
        bad("component: does not render htmlFor={htmlFor}")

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

    if re.search(r'aria-hidden="true"', source):
        ok("component: the visible marker is hidden from assistive technology")
    else:
        bad("component: the marker is not aria-hidden, so a screen reader says asterisk")

    if re.search(r'>\s*\*\s*<', source):
        ok("component: the required marker is a visible asterisk")
    else:
        bad("component: no visible asterisk, so the marker is not visible")

    if re.search(r'sr-only"[^>]*>\s*\(\{requiredText\}\)', source):
        ok("component: sr-only text carries the word the screen reader announces")
    else:
        bad("component: no sr-only text, so the marker rests on colour alone")

    if re.search(r'requiredText\s*=\s*"obligatorio"', source):
        ok("component: the alternate text defaults to a word, not to the glyph")
    else:
        bad("component: requiredText has no default word")

    if re.search(r"row\s*\?", source):
        ok("component: declares the row variant")
    else:
        bad("component: no row variant, so the checkbox label has no shape")

    row_branch = re.search(r"row\s*\?[^,)]*", source)
    if row_branch and "flex" in row_branch.group(0) and "items-center" in row_branch.group(0):
        ok("component: the row variant lays the label beside its control")
    elif "flex" in tokens and "items-center" in tokens:
        ok("component: the row variant lays the label beside its control")
    else:
        bad("component: the row branch does not use a flex row")


def check_artboard(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    html = path.read_text(encoding="utf-8")
    body = section(html, "label")
    if body is None:
        bad('artboard: no <section class="component-section" id="label">')
        return
    ok("artboard: the #label section exists")

    themes = matrices(body)
    for theme in ("light", "dark"):
        if theme not in themes:
            bad(f"artboard: no {theme} matrix in the section, so one theme is unproven")
            continue
        names = re.findall(r'<span class="variant-name">([^<]+)</span>', themes[theme])
        for sample in SAMPLES:
            if any(sample in name for name in names):
                ok(f"artboard: the sample «{sample}» has a name in {theme}")
            else:
                bad(f"artboard: no sample named {sample} in {theme}")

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

    if len(re.findall(r'aria-required="true"', body)) >= 2:
        ok("artboard: the required sample marks its control as required for assistive technology")
    else:
        bad("artboard: the required sample does not mark its control aria-required")

    if len(re.findall(r'sr-only">\s*\(obligatorio\)', html)) >= 2:
        ok("artboard: the alternate text is shipped in both themes")
    else:
        bad("artboard: the section does not ship the (obligatorio) alternate text")

    selectors = rules(styles_of(html))

    label_body = selectors.get(".label")
    if label_body is None:
        bad("artboard: no .label rule to measure")
    else:
        for declared, reason in (
            ("color:var(--foreground)", "the label text is --foreground"),
            ("font-size:var(--text-sm)", "the label sits on the scale"),
            ("font-weight:600", "the weight is the scale's semibold"),
        ):
            if declared in label_body.replace(" ", ""):
                ok(f"artboard .label: {reason}")
            else:
                bad(f"artboard .label: does not declare {declared}")

    row_body = selectors.get(".label-row")
    if row_body is None:
        bad("artboard: no .label-row rule, so the row sample renders as a block")
    elif "display:flex" in row_body.replace(" ", "") and "align-items:center" in row_body.replace(" ", ""):
        ok("artboard .label-row: puts the label beside its control")
    else:
        bad("artboard .label-row: is not a centred flex row")

    req_body = selectors.get(".label .req")
    if req_body is None:
        bad("artboard: no .label .req rule, so the marker has no colour")
    elif "color:var(--destructive)" in req_body.replace(" ", ""):
        ok("artboard .label .req: the marker uses --destructive")
    else:
        bad("artboard .label .req: does not use --destructive")

    sr_body = selectors.get(".sr-only")
    if sr_body is None:
        bad("artboard: no .sr-only rule, so the alternate text would be visible")
    elif "position:absolute" in sr_body.replace(" ", "") and re.search(r"clip(-path)?\s*:", sr_body):
        ok("artboard .sr-only: hides the alternate text without removing it")
    else:
        bad("artboard .sr-only: does not clip the text out of sight")

    for selector in sorted(selectors):
        if not selector.startswith(".label"):
            continue
        offender = MOTION.search(selectors[selector])
        if offender:
            bad(f"artboard {selector}: declares {offender.group(1)}, which is a moving label")
    ok("artboard: no label rule animates")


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
