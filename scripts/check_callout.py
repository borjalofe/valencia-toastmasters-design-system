#!/usr/bin/env python3
"""Contract check for the Callout block (V01-21).

Read-only. Verifies `registry/blocks/callout/callout.tsx`, its artboard section
`#callout`, the artboard CSS, `design/system.md` and `docs/blocks/callout.md`:

1. The block ships four variants (info, success, warning, highlight), a
   required title and body, and an optional CTA.
2. Each variant repeats the token pair of its Alert equivalent on a light
   surface and adds a 4 px left rule that does not replace the 1 px border.
3. A callout is page content, not an ephemeral message: no role, no live
   region, no dismiss action, no timer, no toast, no loose pixel sizes and no
   external resource.
4. The text pairs clear 4.5:1 in light and dark, measured from
   `preset/tokens.css`.
5. The artboard shows every variant with and without CTA in both themes and
   keeps the eyebrow order (23 eyebrows).
6. The sheet and the block doc name the pairs, the rule tokens and the
   difference from Alert.

Exit code 0 only when all pass. Run: python3 scripts/check_callout.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import artboard_css  # noqa: E402
import verify_tokens as token_audit  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "registry" / "blocks" / "callout" / "callout.tsx"
ALERT = ROOT / "registry" / "ui" / "alert.tsx"
TOKENS = ROOT / "preset" / "tokens.css"
ARTBOARD = ROOT / "design" / "system.html"
SHEET = ROOT / "design" / "system.md"
DOC = ROOT / "docs" / "blocks" / "callout.md"

VARIANTS = {
    "info": {
        "surface": "--info-surface",
        "ink": "--info-surface-foreground",
        "rule": "--info",
    },
    "success": {
        "surface": "--success-surface",
        "ink": "--success-surface-foreground",
        "rule": "--success-surface-foreground",
    },
    "warning": {
        "surface": "--warning",
        "ink": "--warning-foreground",
        "rule": "--warning-foreground",
    },
    "highlight": {
        "surface": "--highlight",
        "ink": "--highlight-foreground",
        "rule": "--highlight-strong",
    },
}

TOKEN_NAMES = [
    "--info",
    "--info-surface",
    "--info-surface-foreground",
    "--success-surface",
    "--success-surface-foreground",
    "--warning",
    "--warning-foreground",
    "--highlight",
    "--highlight-foreground",
    "--highlight-strong",
    "--radius-md",
    "--text-sm",
    "--tertiary",
    "--tertiary-foreground",
    "--tertiary-border",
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


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.is_file() else ""


def main() -> int:
    code = strip_comments(read(COMPONENT))
    alert = strip_comments(read(ALERT))
    tokens = read(TOKENS)
    html = read(ARTBOARD)
    styles = artboard_css.styles_of(html)
    rules = artboard_css.rules(styles)
    sheet = read(SHEET)
    doc = read(DOC)

    # 1. Component shape
    print("1. Component shape")
    check(COMPONENT.is_file(), "registry/blocks/callout/callout.tsx exists",
          "registry/blocks/callout/callout.tsx is missing")
    check('data-slot="callout"' in code, 'the root carries data-slot="callout"',
          'the root must carry data-slot="callout"')
    check("export function Callout" in code, "Callout is a named export",
          "Callout must be a named export")
    check("export type CalloutVariant" in code
          and all(f'"{variant}"' in code for variant in VARIANTS),
          "CalloutVariant names info, success, warning and highlight",
          "CalloutVariant must name info, success, warning and highlight")
    check("export type CalloutCta" in code and "label: string" in code and "href: string" in code,
          "CalloutCta declares label and href as text",
          "CalloutCta must declare label and href as text")
    check(re.search(r"variant:\s*CalloutVariant", code) is not None,
          "variant is required in CalloutProps", "CalloutProps must require variant")
    check(re.search(r"title:\s*string", code) is not None
          and re.search(r"body:\s*string", code) is not None,
          "title and body are required strings in CalloutProps",
          "CalloutProps must require title and body")
    check(re.search(r"cta\?:\s*CalloutCta", code) is not None,
          "cta is optional in CalloutProps", "CalloutProps must make cta optional")
    check("export const calloutClasses" in code
          and "export const calloutVariantClasses" in code
          and "export const calloutTitleClasses" in code
          and "export const calloutBodyClasses" in code
          and "export const calloutCtaClasses" in code,
          "the block classes are exported",
          "calloutClasses, calloutVariantClasses, calloutTitleClasses, calloutBodyClasses and calloutCtaClasses must be exported")
    check('data-slot="callout-title"' in code and "{title}" in code,
          "the title renders as callout-title", "the callout must render data-slot=\"callout-title\" with title")
    check('data-slot="callout-body"' in code and "{body}" in code,
          "the body renders as callout-body", "the callout must render data-slot=\"callout-body\" with body")
    check("cta ?" in code and "Button" in code and "asChild" in code
          and 'variant="tertiary"' in code and "cta.href" in code and "cta.label" in code,
          "the optional CTA renders a tertiary Button anchor",
          "the optional CTA must render a tertiary Button asChild anchor with cta.href and cta.label")

    # 2. Variants and token pairs
    print("2. Variants and token pairs")
    check("data-variant={variant}" in code, "the root exposes data-variant",
          "the root must expose data-variant")
    check(re.search(r"calloutClasses\s*=\s*\n?\s*\"[^\"]*\bflex w-full flex-col\b", code) is not None
          and "rounded-md border p-4 text-sm" in code,
          "the base is a clear surface with a 1 px border",
          "calloutClasses must be a clear surface with rounded-md border p-4 text-sm")
    block_match = re.search(r"calloutVariantClasses[^{]*\{(.*?)\n\}", code, re.S)
    block = block_match.group(1) if block_match else ""
    for variant, spec in VARIANTS.items():
        found = re.search(rf'{variant}:\s*(?:\n\s*)?\"([^\"]*)\"', block)
        classes = found.group(1) if found else ""
        surface, ink, rule = spec["surface"], spec["ink"], spec["rule"]
        check(f"border-[var({surface})]" in classes
              and f"bg-[var({surface})]" in classes
              and f"text-[var({ink})]" in classes,
              f"{variant} keeps the alert pair {surface} / {ink}",
              f"{variant} must use border-[var({surface})], bg-[var({surface})] and text-[var({ink})]")
        check("border-l-4" in classes, f"{variant} draws the 4 px left rule",
              f"{variant} must use border-l-4")
        check(f"border-l-[var({rule})]" in classes,
              f"{variant} paints the left rule in {rule}",
              f"{variant} must use border-l-[var({rule})]")
        if variant != "highlight":
            check(f"bg-[var({surface})]" in alert and f"text-[var({ink})]" in alert,
                  f"{variant} matches the Alert equivalent",
                  f"{variant} must repeat the token pair painted by Alert")
        else:
            ok("highlight uses the documented --highlight / --highlight-foreground pair with the --highlight-strong rule")

    # 3. Exclusions
    print("3. Exclusions")
    check(re.search(r"\brole\s*=", code) is None,
          "the callout carries no role or live region",
          "the callout must not carry role or aria-live")
    check("aria-live" not in code, "the callout is not a live region",
          "the callout must not use aria-live")
    for banned, message in (
        ("onDismiss", "the callout must not take an onDismiss handler"),
        ("dismiss", "the callout must not be dismissible"),
        ("setTimeout", "the callout must not time out"),
        ("setInterval", "the callout must not use setInterval"),
        ("sonner", "the callout must not use sonner"),
        ("toast", "the callout must not be a toast"),
    ):
        check(banned not in code, f"no {banned} in the callout", message)
    check(re.search(r"\d+px\b", code) is None, "no loose pixel sizes in the block",
          "the block must not contain loose pixel sizes")
    check("http://" not in code and "https://" not in code,
          "no external resources in the block",
          "the block must not reference an external URL")
    imports = set(re.findall(r'^\s*import .* from "([^"]+)"', code, re.M))
    check(imports <= {"react", "@/lib/utils", "@/registry/ui/button"},
          "imports stay react, @/lib/utils and the Button",
          "unexpected imports in the block")

    # 4. Token pairs measured from preset/tokens.css
    print("4. Token pairs measured from preset/tokens.css")
    tables = token_audit.parse_tokens()
    root = {**tables["theme"], **tables["root"]}
    dark = {**root, **tables["dark"]}
    for variant, spec in VARIANTS.items():
        for token in (spec["surface"], spec["ink"], spec["rule"]):
            check(token in tables["root"],
                  f"{token} is declared in preset/tokens.css",
                  f"{token} must be declared in preset/tokens.css")
        for theme, table in (("light", root), ("dark", dark)):
            fg = token_audit.resolve(spec["ink"], table)
            bg = token_audit.resolve(spec["surface"], table)
            if not fg or not bg or not fg.startswith("#") or not bg.startswith("#"):
                bad(f"{theme} {variant}: cannot resolve {spec['ink']} on {spec['surface']}")
                continue
            value = token_audit.ratio(fg, bg)
            check(value >= 4.5,
                  f"{theme} {variant}: {spec['ink']} on {spec['surface']} = {value:.2f}:1 (needs 4.5)",
                  f"{theme} {variant}: {spec['ink']} on {spec['surface']} = {value:.2f}:1, below 4.5")
    check("--info:" in tokens and "--success-surface:" in tokens
          and "--warning:" in tokens and "--highlight:" in tokens,
          "the four semantic surfaces exist in preset/tokens.css",
          "the four semantic surfaces must exist in preset/tokens.css")

    # 5. Artboard section
    print("5. Artboard section")
    body = artboard_css.section(html, "callout")
    check(body is not None, "#callout section exists", "#callout section is missing")
    body = body or ""
    check('class="eyebrow">21 · Bloques</span>' in body,
          "the section eyebrow reads 21 · Bloques",
          "the #callout eyebrow must read 21 · Bloques")
    check("<h2>Callout</h2>" in body, "the section heading is Callout",
          "the #callout heading must be Callout")
    matrices = artboard_css.matrices(body)
    check(set(matrices) == {"light", "dark"}, "both themes are shown",
          "#callout must show light and dark matrices")
    for theme in ("light", "dark"):
        theme_block = matrices.get(theme, "")
        samples = re.findall(r'<div class="callout callout-([a-z]+)">(.*?)</div>', theme_block, re.S)
        check(len(samples) == 8,
              f"{theme} shows eight callout samples",
              f"{theme} must show eight callout samples (four variants with and without CTA), found {len(samples)}")
        for variant in VARIANTS:
            matched = [content for name, content in samples if name == variant]
            with_cta = [content for content in matched if "callout-cta" in content]
            without_cta = [content for content in matched if "callout-cta" not in content]
            check(len(matched) == 2 and len(with_cta) == 1 and len(without_cta) == 1,
                  f"{theme} shows {variant} with and without CTA",
                  f"{theme} must show {variant} once with CTA and once without")
            check(all("callout-title" in content and "callout-body" in content for content in matched),
                  f"{theme} {variant} renders title and body",
                  f"{theme} {variant} must render callout-title and callout-body")
        check("sin CTA" in theme_block and "con CTA" in theme_block,
              f"{theme} labels the samples with and without CTA",
              f"{theme} must label its samples with and without CTA")
        check('class="btn btn-tertiary callout-cta"' in theme_block,
              f"{theme} CTA uses the tertiary Button",
              f"{theme} CTA must use class=\"btn btn-tertiary callout-cta\"")
    check(re.search(r"<[a-z][^>]*\brole=", body) is None,
          "no callout sample carries a role",
          "the #callout samples must not carry role attributes")
    check("contenido de página" in body,
          "the section explains the callout is page content",
          "the #callout section must explain it is page content")
    check("no se descarta" in body,
          "the section explains it is not dismissible",
          "the #callout hint must say it is not dismissible")
    check('no lleva <code>role="alert"</code>' in body,
          "the section excludes role=\"alert\"",
          "the #callout hint must exclude role=\"alert\"")
    check("filete" in body and "4 px" in body and "no reemplaza" in body,
          "the section explains the 4 px rule does not replace the border",
          "the #callout section must explain the 4 px rule does not replace the border")
    for token in TOKEN_NAMES:
        check(f"<li><code>{token}</code></li>" in body, f"the token list names {token}",
              f"the #callout token list must name {token}")
    loose = re.findall(r"(?<![\w-])\d+px\b", body)
    check(not loose, "the #callout section adds no loose pixel size",
          f"the #callout section has loose pixel sizes: {sorted(set(loose))}")

    # 6. Eyebrow order
    print("6. Eyebrow order")
    eyebrows = re.findall(r'class="eyebrow">(\d+) · ', html)
    check(eyebrows == [f"{n:02d}" for n in range(1, len(eyebrows) + 1)],
          "the eyebrows rise 01..N without gaps",
          "the eyebrows must rise 01..N without gaps")
    check(len(eyebrows) == 23, "the artboard has 23 eyebrows",
          f"the artboard must have 23 eyebrows (found {len(eyebrows)})")
    check(re.search(r'class="eyebrow">21 · Bloques</span>', html) is not None
          and re.search(r'class="eyebrow">22 · Editorial</span>', html) is not None
          and re.search(r'class="eyebrow">23 · Tema oscuro</span>', html) is not None,
          "callout, editorial and dark-theme eyebrows keep their order",
          "the later eyebrows must read 21 Bloques, 22 Editorial, 23 Tema oscuro")

    # 7. Artboard CSS
    print("7. Artboard CSS")
    base = rules.get(".callout", "")
    check("display:flex" in base and "flex-direction:column" in base,
          ".callout stacks title, body and CTA", ".callout must be a column flex")
    check("border:1px solid" in base, ".callout keeps the 1 px surface border",
          ".callout must declare border:1px solid")
    check("border-radius:var(--radius-md)" in base and "font-size:var(--text-sm)" in base,
          ".callout uses --radius-md and --text-sm",
          ".callout must use var(--radius-md) and var(--text-sm)")
    for variant, spec in VARIANTS.items():
        rule = rules.get(f".callout-{variant}", "")
        check(f"border-color:var({spec['surface']})" in rule,
              f".callout-{variant} keeps the {spec['surface']} surface border",
              f".callout-{variant} must set border-color:var({spec['surface']})")
        check(f"background:var({spec['surface']})" in rule
              and f"color:var({spec['ink']})" in rule,
              f".callout-{variant} paints {spec['ink']} on {spec['surface']}",
              f".callout-{variant} must paint {spec['ink']} on {spec['surface']}")
        check(f"border-inline-start:4px solid var({spec['rule']})" in rule,
              f".callout-{variant} draws the 4 px rule in {spec['rule']}",
              f".callout-{variant} must declare border-inline-start:4px solid var({spec['rule']})")
    title_rule = rules.get(".callout-title", "")
    check("font-weight:600" in title_rule, ".callout-title is semibold",
          ".callout-title must use font-weight:600")
    body_rule = rules.get(".callout-body", "")
    check("line-height:1.6" in body_rule, ".callout-body is relaxed",
          ".callout-body must use line-height:1.6")
    cta_rule = rules.get(".callout-cta", "")
    check("align-self:flex-start" in cta_rule, ".callout-cta stays left aligned",
          ".callout-cta must declare align-self:flex-start")

    # 8. Sheet and doc
    print("8. Sheet and doc")
    bullet = next((line for line in sheet.splitlines() if line.startswith("- Callout:")), "")
    check(bool(bullet), "design/system.md has a Callout rule",
          "design/system.md needs a Callout rule")
    for needle in ("4 px", "border-l-4", "no reemplaza", "Alert", 'role="alert"',
                   "no se descarta", "tertiary", "--info-surface",
                   "--info-surface-foreground", "--success-surface",
                   "--success-surface-foreground", "--warning", "--warning-foreground",
                   "--highlight", "--highlight-foreground", "--highlight-strong"):
        check(needle in bullet, f"the sheet rule names {needle}",
              f"the sheet rule must name {needle}")
    check(DOC.is_file(), "docs/blocks/callout.md exists", "docs/blocks/callout.md is missing")
    for needle in ("Callout", "Alert", ".callout-info", ".callout-success",
                   ".callout-warning", ".callout-highlight", 'variant="info"',
                   'variant="highlight"', "cta=", "no es un mensaje efímero",
                   'role="alert"', "no se descarta", "4 px"):
        check(needle in doc, f"the doc explains {needle}", f"the doc must explain {needle}")
    for token in TOKEN_NAMES:
        check(token in doc, f"the doc lists {token}", f"the doc must list {token}")

    if failures:
        print(f"\nRESULT: {len(failures)} check(s) failed out of {checks}")
        for failure in failures:
            print(f"  - {failure}")
    else:
        print(f"\nRESULT: all {checks} checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
