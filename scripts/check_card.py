#!/usr/bin/env python3
"""Card contract: rest border, hover elevation, navy panel and measured pairs.

A card is a bordered surface that lifts on hover. At rest it has no shadow at
all, so a grid of cards reads as boxes; the elevation arrives on hover as
`--shadow-card` plus a 2 px rise, and it arrives without touching the box:
`translateY(-2px)` moves what is painted, not what is laid out. The reference
site's hard rest shadow and `scale(1.03)` are left out on purpose.

Rules:
  1. The component ships the six parts (Card, CardHeader, CardTitle,
     CardDescription, CardContent, CardFooter) with their `data-slot` markers.
  2. Rest is a `--border` edge at `--radius-lg` with no shadow; hover adds
     `--shadow-card` and a 2 px rise, and nothing on hover resizes the box or
     the text.
  3. The navy variant paints `--info` with `--info-foreground`, and its
     description keeps that pair instead of dropping to `--muted-foreground`.
  4. `verify_tokens.py` measures the navy pair and the description pair in both
     themes.
  5. The artboard ships the four cases plus the hover sample in both themes,
     with a named image in the photo sample and the hover state painted by CSS.
  6. No `scale(` anywhere: the hover changes paint, never layout.

Usage: check_card.py [component.tsx] [artboard.html]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

from artboard_css import matrices, rules, section, styles_of

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_COMPONENT = ROOT / "registry" / "ui" / "card.tsx"
DEFAULT_ARTBOARD = ROOT / "design" / "system.html"
VERIFY_TOKENS = ROOT / "scripts" / "verify_tokens.py"

SLOTS = ("card", "card-header", "card-title", "card-description", "card-content", "card-footer")
CSS_PAIRS = {
    "default": (
        ("border:1pxsolidvar(--border)", "the rest edge is --border"),
        ("border-radius:var(--radius-lg)", "the card takes --radius-lg"),
        ("background:var(--background)", "the rest surface is the page"),
    ),
    "navy": (
        ("border-color:var(--info)", "the navy edge is --info"),
        ("background:var(--info)", "the navy surface is --info"),
        ("color:var(--info-foreground)", "the navy text is --info-foreground"),
    ),
}
FORBIDDEN = (
    ("scale(", "the hover never scales: scaling reflows the text"),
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


def const_string(source: str, name: str) -> str:
    match = re.search(rf'const {name} =\s*"([^"]*)"', source, re.S)
    return match.group(1) if match else ""


def variant_block(source: str) -> str:
    match = re.search(r"const cardVariantClasses = \{(.*?)\n\}", source, re.S)
    return match.group(1) if match else ""


def check_component(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    source = path.read_text(encoding="utf-8")
    code = re.sub(r"/\*.*?\*/", "", source, flags=re.S)
    code = re.sub(r"(?m)^\s*//.*$", "", code)
    base = const_string(source, "cardClasses")
    block = variant_block(source)

    if not base:
        bad("component: no cardClasses string to measure")
        return
    if not block:
        bad("component: no cardVariantClasses map to measure")
        return

    keys = re.findall(r"(?m)^\s*([a-z]+):", block)
    if set(keys) == {"default", "navy"} and len(keys) == 2:
        ok("component: exactly two variants, default and navy")
    else:
        bad(f"component: variants are {sorted(keys)}, wanted exactly ['default', 'navy']")

    for slot in SLOTS:
        if f'data-slot="{slot}"' in code:
            ok(f"component: ships the {slot} slot")
        else:
            bad(f"component: no {slot} slot")

    for name in ("CardHeader", "CardTitle", "CardDescription", "CardContent", "CardFooter"):
        if re.search(rf"\bfunction {name}\(", code):
            ok(f"component: exports {name}")
        else:
            bad(f"component: no {name} component")

    if 'data-variant={variant}' in code:
        ok("component: the variant reaches the DOM as data-variant")
    else:
        bad("component: does not write data-variant from the variant prop")

    # Rest: no shadow at all. Only the hover-prefixed shadow is allowed.
    rest = base.replace("hover:shadow-[var(--shadow-card)]", "").replace(
        "transition-[box-shadow,transform]", ""
    )
    if "shadow" not in rest:
        ok("component: no shadow at rest, only on hover")
    else:
        bad("component: declares a shadow outside the hover state")

    if "rounded-lg" in base:
        ok("component: the root takes rounded-lg (--radius-lg)")
    else:
        bad("component: the root does not take rounded-lg")

    if "hover:shadow-[var(--shadow-card)]" in base:
        ok("component: hover applies --shadow-card")
    else:
        bad("component: hover does not apply --shadow-card")

    if "hover:-translate-y-0.5" in base:
        ok("component: hover rises 2 px with -translate-y-0.5")
    else:
        bad("component: hover does not rise 2 px")

    if "transition-[box-shadow,transform]" in base:
        ok("component: only box-shadow and transform animate")
    else:
        bad("component: does not restrict the transition to box-shadow and transform")

    for literal, reason in (
        ("duration-[var(--duration-base)]", "the transition takes --duration-base"),
        ("ease-[var(--ease-in-out)]", "the transition takes --ease-in-out"),
    ):
        if literal in base:
            ok(f"component: {reason}")
        else:
            bad(f"component: no {literal} — {reason}")

    for prefix in ("hover:text-", "hover:w-", "hover:h-", "hover:p-", "hover:scale"):
        if prefix in base:
            bad(f"component: {prefix} — hover never resizes the box or the text")
        else:
            ok(f"component: no {prefix} — hover never resizes the box or the text")

    if "border-[var(--border)]" in block:
        ok("component default: the rest edge is --border")
    else:
        bad("component default: does not draw the edge with --border")

    for literal, reason in (
        ("border-[var(--info)]", "the navy edge is --info"),
        ("bg-[var(--info)]", "the navy surface is --info"),
        ("text-[var(--info-foreground)]", "the navy text is --info-foreground"),
    ):
        if literal in block:
            ok(f"component navy: {literal} — {reason}")
        else:
            bad(f"component navy: no {literal} — {reason}")

    description = const_string(source, "cardDescriptionClasses")
    if "text-[var(--muted-foreground)]" in description:
        ok("component description: rests on --muted-foreground")
    else:
        bad("component description: does not rest on --muted-foreground")
    if "group-data-[variant=navy]:text-[var(--info-foreground)]" in description:
        ok("component description: switches to --info-foreground on navy")
    else:
        bad("component description: keeps --muted-foreground on navy")
    if "group" in base.split():
        ok("component: the root is a group, so the description can read the variant")
    else:
        bad("component: the root is not a group, so the navy description override cannot fire")

    for literal, reason in FORBIDDEN:
        if literal in code:
            bad(f"component: {literal} — {reason}")
        else:
            ok(f"component: no {literal} — {reason}")
    for token in ("carousel", "carrusel"):
        if token in code.lower():
            bad(f"component: {token} — the card carousel is out of scope")
        else:
            ok(f"component: no {token} — the card carousel is out of scope")


def check_artboard(path: Path) -> None:
    if not path.exists():
        bad(f"{path.relative_to(ROOT)} does not exist")
        return
    html = path.read_text(encoding="utf-8")
    body = section(html, "card")
    if body is None:
        bad('artboard: no <section class="component-section" id="card">')
        return
    ok("artboard: the #card section exists")

    themes = matrices(body)
    for theme in ("light", "dark"):
        if theme not in themes:
            bad(f"artboard: no {theme} matrix in the section, so one theme is unproven")
            continue
        sample = themes[theme]
        cards = len(re.findall(r'<div class="card(?: is-hover)?"', sample))
        if cards == 5:
            ok(f"artboard {theme}: renders 5 cards (four cases plus the hover sample)")
        else:
            bad(f"artboard {theme}: renders {cards} cards, wanted 5 (four cases plus hover)")

        navy = len(re.findall(r'<div class="card" data-variant="navy"', sample))
        if navy == 1:
            ok(f"artboard {theme}: one navy card with data-variant=\"navy\"")
        else:
            bad(f"artboard {theme}: {navy} navy card(s), wanted 1")

        hover = len(re.findall(r'<div class="card is-hover"', sample))
        if hover == 1:
            ok(f"artboard {theme}: one hover sample card")
        else:
            bad(f"artboard {theme}: {hover} hover sample(s), wanted 1")

        titles = sample.count('class="card-title"')
        descriptions = sample.count('class="card-description"')
        contents = sample.count('class="card-content"')
        if titles == 5 and descriptions == 4 and contents == 5:
            ok(f"artboard {theme}: every card has a title and content, the four cases a description")
        else:
            bad(
                f"artboard {theme}: {titles} title(s), {descriptions} description(s) "
                f"and {contents} content(s) for 5 cards"
            )

        media = re.findall(
            r'<div class="card-media"><svg [^>]*role="img" aria-label="([^"]+)"', sample
        )
        if len(media) == 1 and media[0].strip():
            ok(f"artboard {theme}: the photo sample carries a named image")
        else:
            bad(f"artboard {theme}: the photo sample has no named image")

        footer = re.search(r'<div class="card-footer">(.*?)</div>', sample, re.S)
        if footer and footer.group(1).count('href="#"') == 2:
            ok(f"artboard {theme}: the actions sample has two actions in the footer")
        else:
            bad(f"artboard {theme}: the actions sample does not carry two actions in the footer")

    selectors = rules(styles_of(html))
    base_rule = selectors.get(".card")
    if base_rule is None:
        bad("artboard: no .card rule")
    else:
        compact = base_rule.replace(" ", "")
        for declared, reason in CSS_PAIRS["default"]:
            if declared in compact:
                ok(f"artboard .card: {reason}")
            else:
                bad(f"artboard .card: does not declare {declared}")
        if "box-shadow:" not in compact:
            ok("artboard .card: no box-shadow at rest")
        else:
            bad("artboard .card: declares a box-shadow at rest")

    navy_rule = selectors.get('.card[data-variant="navy"]')
    if navy_rule is None:
        bad('artboard: no .card[data-variant="navy"] rule')
    else:
        compact = navy_rule.replace(" ", "")
        for declared, reason in CSS_PAIRS["navy"]:
            if declared in compact:
                ok(f"artboard .card[data-variant=\"navy\"]: {reason}")
            else:
                bad(f"artboard .card[data-variant=\"navy\"]: does not declare {declared}")

    for selector in (".card:hover", ".card.is-hover"):
        found = selectors.get(selector)
        if found is None:
            bad(f"artboard: no {selector} rule")
            continue
        compact = found.replace(" ", "")
        if "box-shadow:var(--shadow-card)" in compact:
            ok(f"artboard {selector}: applies --shadow-card")
        else:
            bad(f"artboard {selector}: does not apply --shadow-card")
        if "transform:translateY(-2px)" in compact:
            ok(f"artboard {selector}: rises 2 px")
        else:
            bad(f"artboard {selector}: does not rise 2 px")

    description_navy = selectors.get('.card[data-variant="navy"] .card-description')
    if description_navy and "color:var(--info-foreground)" in description_navy.replace(" ", ""):
        ok("artboard: the navy description keeps --info-foreground")
    else:
        bad("artboard: the navy description does not keep --info-foreground")

    if "scale(" in styles_of(html):
        bad("artboard: a scale() survives in the stylesheet, and the hover never scales")
    else:
        ok("artboard: no scale() in the stylesheet")


def check_tokens() -> None:
    if not VERIFY_TOKENS.exists():
        bad("tokens: scripts/verify_tokens.py does not exist, so card contrast is unmeasured")
        return
    source = VERIFY_TOKENS.read_text(encoding="utf-8")
    pairs = (
        (
            '("info-foreground on info", "info-foreground", "info", 4.5)',
            "the light navy pair is measured",
        ),
        (
            '("dark info-foreground on info", "info-foreground", "info", 4.5)',
            "the dark navy pair is measured",
        ),
        (
            '("muted-foreground on background", "muted-foreground", "background", 4.5)',
            "the light description pair is measured",
        ),
        (
            '("dark muted-foreground on background", "muted-foreground", "background", 4.5)',
            "the dark description pair is measured",
        ),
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
    check_tokens()
    if failures:
        print(f"\nRESULT: {len(failures)} failure(s) out of {checks} checks")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print(f"\nRESULT: all {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
