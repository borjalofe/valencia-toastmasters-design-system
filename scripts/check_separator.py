#!/usr/bin/env python3
"""Check the separator contract.

Rules (V01-16):
1. The component wraps the Radix separator: Radix owns the role, so the
   component never writes one.
2. Decorative by default: `decorative` defaults to true and therefore Radix
   renders role="none"; the semantic variant is opt-in and carries
   role="separator" with its aria-orientation.
3. Both orientations exist and default to horizontal.
4. Thickness is 1 px in both orientations (h-px / w-px) and the colour is
   --border; a separator never takes --input, which bounds a control.
5. The artboard section `#separator` shows a horizontal separator, a vertical
   separator and one inside a card, in both themes; the decorative samples sit
   outside the accessibility tree and the semantic ones carry their orientation.
6. Section CSS paints --border at 1 px and never mentions --input.
7. verify_tokens.py keeps the documented exception for --border below 3:1,
   the token sheet still calls --border decorative only, and the sheet's rule
   states decorative border against control border.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from artboard_css import matrices, rules, section, styles_of  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "registry/ui/separator.tsx"
ARTBOARD = ROOT / "design/system.html"
TOKENS = ROOT / "preset/tokens.css"
VERIFY_TOKENS = ROOT / "scripts/verify_tokens.py"
SHEET = ROOT / "design/system.md"
PACKAGE = ROOT / "package.json"

failures: list[str] = []
checks = 0


def ok(message: str) -> None:
    global checks
    checks += 1
    print(f"  ok    {message}")


def bad(message: str) -> None:
    global checks
    checks += 1
    failures.append(message)
    print(f"  FAIL  {message}")


def check(condition: bool, message: str, failure: str | None = None) -> None:
    if condition:
        ok(message)
    else:
        bad(failure or message)


def strip_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return re.sub(r"^\s*//.*$", "", text, flags=re.M)


def check_component(path: Path) -> None:
    text = strip_comments(path.read_text(encoding="utf-8"))

    print("1. Radix primitive owns the role")
    check(
        'from "@radix-ui/react-separator"' in text,
        "component wraps the Radix separator",
        "component does not import @radix-ui/react-separator",
    )
    check(
        "SeparatorPrimitive.Root" in text,
        "component renders SeparatorPrimitive.Root",
        "component does not render SeparatorPrimitive.Root",
    )
    check(
        "role=" not in text,
        "component writes no role of its own",
        "component writes a role of its own; Radix owns it",
    )
    check(
        "aria-orientation" not in text,
        "component writes no aria-orientation of its own",
        "component writes aria-orientation of its own; Radix owns it",
    )
    check(
        'data-slot="separator"' in text,
        "root declares data-slot=separator",
        "root does not declare data-slot=separator",
    )

    print("2. Decorative by default, orientation horizontal by default")
    check(
        re.search(r"^\s*decorative = true,\s*$", text, re.M) is not None,
        "decorative defaults to true",
        "decorative does not default to true",
    )
    check(
        re.search(r'^\s*orientation = "horizontal",\s*$', text, re.M) is not None,
        "orientation defaults to horizontal",
        "orientation does not default to horizontal",
    )
    check(
        "decorative={decorative}" in text and "orientation={orientation}" in text,
        "both props reach the Radix root",
        "the decorative or orientation prop does not reach the Radix root",
    )

    print("3. One pixel in --border")
    for token in (
        "data-[orientation=horizontal]:h-px",
        "data-[orientation=horizontal]:w-full",
        "data-[orientation=vertical]:w-px",
        "data-[orientation=vertical]:self-stretch",
        "bg-[var(--border)]",
    ):
        check(token in text, f"component carries {token}", f"component is missing {token}")
    check(
        "--input" not in text,
        "component never takes --input",
        "component uses --input; a separator is not a control edge",
    )
    widths = re.findall(r"(?<![\w-])(?:h|w|size)-\[?\d", text)
    check(
        not widths,
        "no fixed thickness outside h-px / w-px",
        f"component fixes a thickness: {', '.join(widths)}",
    )

    print("4. Exports")
    block = re.search(r"^export \{([^}]*)\}", text, re.M | re.S)
    names = [name.strip() for name in block.group(1).split(",") if name.strip()] if block else []
    missing = [name for name in ("Separator", "separatorClasses") if name not in names]
    check(
        not missing,
        "exports the component and its class constant",
        f"exports are incomplete: {', '.join(missing)}",
    )


def check_artboard(path: Path) -> None:
    html = path.read_text(encoding="utf-8")

    print("5. Artboard markup")
    body = section(html, "separator")
    check(body is not None, "section #separator exists", "section #separator is missing")
    if body is None:
        return

    themes = matrices(body)
    for theme in ("light", "dark"):
        sample = themes.get(theme)
        check(sample is not None, f"theme {theme} has a sample", f"theme {theme} has no sample")
        if sample is None:
            continue

        horizontal = re.findall(r'class="separator separator-horizontal"[^>]*', sample)
        vertical = re.findall(r'class="separator separator-vertical"[^>]*', sample)
        check(len(horizontal) >= 2, f"{theme}: a horizontal separator is shown") if horizontal else bad(
            f"{theme}: no horizontal separator"
        )
        check(bool(vertical), f"{theme}: a vertical separator is shown", f"{theme}: no vertical separator")

        decorative = re.findall(r'class="separator[^"]*"[^>]*role="none"', sample)
        check(
            len(decorative) == 2,
            f"{theme}: two decorative separators, one per orientation",
            f"{theme}: {len(decorative)} decorative separator(s), wanted 2",
        )
        check(
            'role="none" aria-orientation' not in sample,
            f"{theme}: decorative separators announce no orientation",
            f"{theme}: a decorative separator carries aria-orientation",
        )

        semantic_h = re.search(
            r'class="separator separator-horizontal"[^>]*role="separator" aria-orientation="horizontal"',
            sample,
        )
        semantic_v = re.search(
            r'class="separator separator-vertical"[^>]*role="separator" aria-orientation="vertical"',
            sample,
        )
        check(
            semantic_h is not None,
            f"{theme}: the semantic horizontal separator carries role and orientation",
            f"{theme}: the semantic horizontal separator lacks role=separator or aria-orientation=horizontal",
        )
        check(
            semantic_v is not None,
            f"{theme}: the semantic vertical separator carries role and orientation",
            f"{theme}: the semantic vertical separator lacks role=separator or aria-orientation=vertical",
        )

        inside = re.search(
            r'<div class="card"[^>]*>.*?class="separator separator-horizontal"[^>]*role="separator"',
            sample,
            re.S,
        )
        check(
            inside is not None,
            f"{theme}: a semantic separator sits inside a card",
            f"{theme}: no semantic separator inside a card",
        )

    print("6. Section CSS")
    sheet = rules(styles_of(html))
    base = sheet.get(".separator", "")
    container = " ".join(
        declarations for selector, declarations in sheet.items() if selector.startswith(".separator")
    )
    check(
        "background:var(--border)" in base,
        ".separator paints --border",
        ".separator does not paint --border",
    )
    check(
        "block-size:1px" in sheet.get(".separator-horizontal", ""),
        ".separator-horizontal is 1px tall",
        ".separator-horizontal is not 1px tall",
    )
    check(
        "inline-size:1px" in sheet.get(".separator-vertical", ""),
        ".separator-vertical is 1px wide",
        ".separator-vertical is not 1px wide",
    )
    check(
        "input" not in container,
        "no separator rule mentions --input",
        "a separator rule mentions --input",
    )
    check(
        "role=" not in container and "aria-hidden" not in container,
        "CSS never fakes the accessibility tree",
        "a separator rule sets a role or aria-hidden in CSS",
    )


def check_tokens() -> None:
    print("7. Documented exception and sheet rule")
    source = VERIFY_TOKENS.read_text(encoding="utf-8")
    check(
        "documented exception (decorative border, must stay below 3:1)" in source,
        "verify_tokens documents the decorative border exception",
        "verify_tokens no longer documents the decorative border exception",
    )
    check(
        "documented as decorative-only" in source,
        "verify_tokens prints the decorative border ratio",
        "verify_tokens does not print the decorative border ratio",
    )
    check(
        "passes 3:1, so the rule that it must not carry control boundaries is stale" in source,
        "verify_tokens fails when --border reaches 3:1",
        "verify_tokens no longer fails when --border reaches 3:1",
    )

    tokens = TOKENS.read_text(encoding="utf-8")
    border = re.search(r"^\s*--border:.*$", tokens, re.M)
    check(
        border is not None and "decorative only" in border.group(0),
        "the token sheet calls --border decorative only",
        "--border is no longer described as decorative only",
    )

    sheet = SHEET.read_text(encoding="utf-8")
    check(
        "a decorative border is not a control border" in sheet,
        "the sheet states decorative border against control border",
        "the sheet lacks the decorative border against control border rule",
    )
    check(
        "documented exception" in sheet,
        "the sheet points at the verifier exception",
        "the sheet does not mention the documented verifier exception",
    )

    package = PACKAGE.read_text(encoding="utf-8")
    check(
        '"@radix-ui/react-separator"' in package,
        "package.json declares the Radix separator",
        "package.json does not declare @radix-ui/react-separator",
    )


def main(argv: list[str]) -> int:
    component = Path(argv[1]) if len(argv) > 1 else COMPONENT
    artboard = Path(argv[2]) if len(argv) > 2 else ARTBOARD

    check_component(component)
    check_artboard(artboard)
    check_tokens()

    if failures:
        print(f"\nRESULT: {len(failures)} failure(s) out of {checks} checks")
        return 1
    print(f"\nRESULT: all {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
