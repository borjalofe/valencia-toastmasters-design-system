#!/usr/bin/env python3
"""Check the badge contract.

Rules (V01-15):
1. Exactly three variants, each with its own token pair: `default` is the
   maroon chip (--brand-maroon-500 with --brand-surface-0 on top, 10.08:1),
   `highlight` is the attention chip (--highlight with --highlight-foreground,
   11.52:1 with ink) and `outline` draws --border with --foreground on the
   surface behind it.
2. White on --highlight-strong is forbidden: it never reaches 4.5:1, so no
   badge may reference that token as a text colour.
3. A badge is not a control: its root is a span, it has no click handler, no
   dismiss action and no hover or focus styling.
4. Sized by the sheet: compact with --text-caption and --radius-sm, the radius
   reserved for chips and badges.
5. The label style is opt-in: text-transform: uppercase with letter-spacing
   --tracking-caps (0.08em), applied only when `label` is set, never to body
   text.
6. Artboard: section `#badge` shows the three variants loose and inside a card,
   in both themes; the label sample carries the uppercase style.
7. Section CSS paints each variant from its own tokens and uppercases only the
   label badge.
8. verify_tokens.py declares the maroon pair and the highlight pair in both
   themes, and preset/tokens.css declares --tracking-caps as 0.08em.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from artboard_css import matrices, rules, section, styles_of  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "registry/ui/badge.tsx"
ARTBOARD = ROOT / "design/system.html"
TOKENS = ROOT / "preset/tokens.css"
VERIFY_TOKENS = ROOT / "scripts/verify_tokens.py"

VARIANTS = {
    "default": ("bg-[var(--brand-maroon-500)]", "text-[var(--brand-surface-0)]"),
    "highlight": ("bg-[var(--highlight)]", "text-[var(--highlight-foreground)]"),
    "outline": ("border-[var(--border)]", "text-[var(--foreground)]"),
}

FORBIDDEN_CLASS_PREFIXES = ("hover:", "focus:", "active:", "cursor-")
FORBIDDEN_TEXT = ("onClick", "onDismiss", "role=\"button\"", "tabIndex", "highlight-strong")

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


def check(condition: bool, message: str) -> None:
    if condition:
        ok(message)
    else:
        bad(message)


def const_string(text: str, name: str) -> str:
    match = re.search(rf'^const {name} =\s*\n?\s*"([^"]*)"', text, re.M)
    return match.group(1) if match else ""


def object_strings(text: str, name: str) -> dict[str, str]:
    match = re.search(rf"^const {name} = \{{(.*?)^\}}", text, re.M | re.S)
    if not match:
        return {}
    return dict(re.findall(r'^\s*(\w+):\s*"([^"]*)"', match.group(1), re.M))


def strip_comments(text: str) -> str:
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    return re.sub(r"^\s*//.*$", "", text, flags=re.M)


def check_component(path: Path) -> None:
    text = strip_comments(path.read_text(encoding="utf-8"))
    base = const_string(text, "badgeClasses")
    variants = object_strings(text, "badgeVariantClasses")
    label = const_string(text, "badgeLabelClasses")

    print("1. Component variants")
    check(
        set(variants) == set(VARIANTS),
        f"variants are {', '.join(sorted(VARIANTS))}"
        if set(variants) == set(VARIANTS)
        else f"variants are {', '.join(sorted(variants)) or 'none'}, wanted {', '.join(sorted(VARIANTS))}",
    )
    for name, needed in VARIANTS.items():
        classes = variants.get(name, "")
        missing = [token for token in needed if token not in classes]
        check(
            not missing,
            f"variant {name} paints its own tokens",
        ) if not missing else bad(f"variant {name} is missing {', '.join(missing)}")
    check(
        "bg-" not in variants.get("outline", ""),
        "outline draws no fill"
    ) if "bg-" not in variants.get("outline", "") else bad("outline carries a background fill")

    print("2. Badge is not a control")
    check('data-slot="badge"' in text, "root declares data-slot=badge")
    check("data-variant={variant}" in text, "root mirrors the variant into data-variant")
    check("<span" in text and "<button" not in text, "root is a span and not a button")
    found = [token for token in FORBIDDEN_TEXT if token in text]
    check(not found, "no click handler, dismiss action or forbidden token") if not found else bad(
        f"component carries forbidden token(s): {', '.join(found)}"
    )
    found = [prefix for prefix in FORBIDDEN_CLASS_PREFIXES if prefix in text]
    check(not found, "no interactive state classes") if not found else bad(
        f"component carries interactive class(es): {', '.join(found)}"
    )

    print("3. Size and shape from the sheet")
    check("text-caption" in base, "compact size takes --text-caption") if "text-caption" in base else bad(
        "base classes do not take --text-caption"
    )
    check("rounded-sm" in base, "shape takes --radius-sm") if "rounded-sm" in base else bad(
        "base classes do not take --radius-sm"
    )
    check("uppercase" not in base, "the base badge is not uppercase") if "uppercase" not in base else bad(
        "the base classes uppercase every badge"
    )

    print("4. Label style")
    check("uppercase" in label, "label style uppercases") if "uppercase" in label else bad(
        "label style does not uppercase"
    )
    check("tracking-caps" in label, "label style takes --tracking-caps") if "tracking-caps" in label else bad(
        "label style does not take --tracking-caps"
    )
    check("label && badgeLabelClasses" in text, "the label style only fires when label is set") if (
        "label && badgeLabelClasses" in text
    ) else bad("the label style is not gated by the label prop")

    print("5. Exports")
    block = re.search(r"^export \{([^}]*)\}", text, re.M | re.S)
    names = [name.strip() for name in block.group(1).split(",") if name.strip()] if block else []
    wanted = ("Badge", "badgeClasses", "badgeVariantClasses", "badgeLabelClasses")
    missing = [name for name in wanted if name not in names]
    check(not missing, "exports the component and its class constants") if not missing else bad(
        f"exports are incomplete: {', '.join(missing)}"
    )

def check_artboard(path: Path) -> None:
    html = path.read_text(encoding="utf-8")

    print("6. Artboard markup")
    body = section(html, "badge")
    check(body is not None, "section #badge exists") if body is not None else bad("section #badge is missing")
    if body is None:
        return

    themes = matrices(body)
    wanted_badges = {"default": 2, "highlight": 2, "outline": 3}

    for theme in ("light", "dark"):
        sample = themes.get(theme)
        check(sample is not None, f"theme {theme} has a sample") if sample is not None else bad(
            f"theme {theme} has no sample"
        )
        if sample is None:
            continue
        for name, want in wanted_badges.items():
            got = len(re.findall(rf'class="badge [^"]*\bbadge-{name}\b', sample))
            check(got == want, f"{theme}: {got} {name} badge(s), wanted {want}") if got == want else bad(
                f"{theme}: {got} {name} badge(s), wanted {want}"
            )
        got = len(re.findall(r'class="badge [^"]*\bbadge-label\b', sample))
        check(got == 1, f"{theme}: one label badge, got {got}") if got == 1 else bad(
            f"{theme}: {got} label badge(s), wanted 1"
        )
        inside = re.search(r'<div class="card"[^>]*>.*?class="badge ', sample, re.S)
        check(inside is not None, f"{theme}: a badge sits inside a card") if inside is not None else bad(
            f"{theme}: no badge inside a card"
        )

    print("7. Section CSS")
    sheet = rules(styles_of(html))
    base = sheet.get(".badge", "")
    check("var(--text-caption)" in base, ".badge takes --text-caption") if "var(--text-caption)" in base else bad(
        ".badge does not take --text-caption"
    )
    check("var(--radius-sm)" in base, ".badge takes --radius-sm") if "var(--radius-sm)" in base else bad(
        ".badge does not take --radius-sm"
    )
    for selector, needed in (
        (".badge-default", ("background:var(--brand-maroon-500)", "color:var(--brand-surface-0)")),
        (".badge-highlight", ("background:var(--highlight)", "color:var(--highlight-foreground)")),
        (".badge-outline", ("var(--border)", "color:var(--foreground)")),
    ):
        declarations = sheet.get(selector, "")
        missing = [token for token in needed if token not in declarations]
        check(not missing, f"{selector} paints its own tokens") if not missing else bad(
            f"{selector} is missing {', '.join(missing)}"
        )
    label_rule = sheet.get(".badge-label", "")
    check("text-transform:uppercase" in label_rule, ".badge-label uppercases") if (
        "text-transform:uppercase" in label_rule
    ) else bad(".badge-label does not uppercase")
    check("letter-spacing:var(--tracking-caps)" in label_rule, ".badge-label takes --tracking-caps") if (
        "letter-spacing:var(--tracking-caps)" in label_rule
    ) else bad(".badge-label does not take --tracking-caps")

    badge_rules = {selector: declarations for selector, declarations in sheet.items() if selector.startswith(".badge")}
    bodied = [selector for selector, declarations in badge_rules.items() if "uppercase" in declarations and selector != ".badge-label"]
    check(not bodied, "no other badge rule uppercases") if not bodied else bad(
        f"uppercase leaks to {', '.join(bodied)}"
    )
    leaks = [selector for selector, declarations in badge_rules.items() if "highlight-strong" in declarations]
    check(not leaks, "no sheet rule paints --highlight-strong") if not leaks else bad(
        f"--highlight-strong is painted by {', '.join(leaks)}"
    )


def check_tokens() -> None:
    print("8. Token pairs and tracking value")
    source = VERIFY_TOKENS.read_text(encoding="utf-8")
    literals = (
        '("highlight-foreground on highlight", "highlight-foreground", "highlight", 4.5)',
        '("dark highlight-foreground on highlight", "highlight-foreground", "highlight", 4.5)',
        '("badge maroon foreground on maroon", "brand-surface-0", "brand-maroon-500", 4.5)',
        '("dark badge maroon foreground on maroon", "brand-surface-0", "brand-maroon-500", 4.5)',
    )
    for literal in literals:
        check(literal in source, f"verify_tokens declares {literal.split('(')[1].split(',')[0]}") if (
            literal in source
        ) else bad(f"verify_tokens does not declare {literal}")

    tokens = TOKENS.read_text(encoding="utf-8")
    check("--tracking-caps: 0.08em" in tokens, "--tracking-caps is 0.08em") if (
        "--tracking-caps: 0.08em" in tokens
    ) else bad("--tracking-caps is not 0.08em")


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
