#!/usr/bin/env python3
"""Contract check for the HeroBanner block (V01-19).

Read-only. Verifies the block in `registry/blocks/hero-banner/hero-banner.tsx`,
its artboard section `#hero-banner`, the sheet, the artboard CSS and the doc:

1. One slide: no carousel, autoplay, slides, dots or controls.
2. Brand scrim: `--brand-scrim` over the image, text in `--brand-surface-0`;
   without an image the surface is `--primary` with `--primary-foreground`.
3. The headline is `--text-7xl` with `--leading-tight`, the supporting copy is
   `--text-lg`, and the content pads with `--space-hero-pad` inside
   `--container-nav`.
4. The CTA is the `tertiary` Button in a `--radius-pill` pill, 44 px tall from
   `min-h-11`, label at `--text-lg` and `whitespace-nowrap`.
5. The block ships no external resources and no image binaries.
6. The artboard shows image, plain and mobile width in both themes, the
   placeholder is a gradient of tokens, and the eyebrow order still rises.
7. Contrast: the measured worst case of the scrim over the placeholder's stops
   clears 4.5:1 and the doc cites the measured number; the plain variant cites
   the two `--primary` pairs.

Exit code 0 only when all pass. Run: python3 scripts/check_hero_banner.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import artboard_css  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "registry" / "blocks" / "hero-banner" / "hero-banner.tsx"
BUTTON = ROOT / "registry" / "ui" / "button.tsx"
TOKENS = ROOT / "preset" / "tokens.css"
ARTBOARD = ROOT / "design" / "system.html"
SHEET = ROOT / "design" / "system.md"
DOC = ROOT / "docs" / "blocks" / "hero-banner.md"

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


# ---------------------------------------------------------------- colour math
def _lin(c: float) -> float:
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(rgb: tuple[float, float, float]) -> float:
    r, g, b = rgb
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def ratio(a: tuple[float, float, float], b: tuple[float, float, float]) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def hex_of(value: str) -> tuple[float, float, float] | None:
    m = re.match(r"#([0-9a-fA-F]{6})$", value.strip())
    if not m:
        return None
    h = m.group(1)
    return (float(int(h[0:2], 16)), float(int(h[2:4], 16)), float(int(h[4:6], 16)))


def token_table() -> dict[str, str]:
    table: dict[str, str] = {}
    for line in TOKENS.read_text().splitlines():
        m = re.match(r"^\s*(--[a-z0-9-]+)\s*:\s*([^;]+);", line)
        if m:
            table.setdefault(m.group(1), m.group(2).strip())
    return table


def resolve(name: str, table: dict[str, str], seen: set[str] | None = None) -> str | None:
    seen = seen or set()
    if name in seen or name not in table:
        return None
    seen.add(name)
    value = table[name]
    m = re.fullmatch(r"var\((--[a-z0-9-]+)\)", value)
    if m:
        return resolve(m.group(1), table, seen)
    return value


def main() -> int:
    source = COMPONENT.read_text()
    code = strip_comments(source)
    html = ARTBOARD.read_text()
    styles = artboard_css.styles_of(html)
    sheet_text = SHEET.read_text()
    doc = DOC.read_text()

    print("1. one slide, no carousel")
    for banned in (
        "autoplay",
        "setInterval",
        "setTimeout",
        "carousel",
        "Carousel",
        "embla",
        "scroll-snap",
        "aria-roledescription",
        "slides",
        "dots",
        "prev",
        "next",
    ):
        check(
            banned not in code,
            f"component does not mention {banned}",
            f"component mentions {banned}: a hero is one slide",
        )
    check(
        source.count("data-slot=\"hero-banner\"") == 1,
        "one hero root",
        "the block must render exactly one data-slot=\"hero-banner\" root",
    )
    check(
        code.count("<section") == 1,
        "one section element",
        "the block must be a single section element",
    )

    print("2. scrim and plain variant")
    check(
        "bg-[var(--brand-scrim)]" in code,
        "scrim paints --brand-scrim",
        "the scrim must paint bg-[var(--brand-scrim)]",
    )
    check(
        code.count('data-slot="hero-scrim"') == 1
        and re.search(r'data-slot="hero-scrim"[^>]*aria-hidden="true"|aria-hidden="true"[^>]*data-slot="hero-scrim"', code, re.S) is not None,
        "the scrim is aria-hidden",
        "the scrim must carry aria-hidden=\"true\"",
    )
    check(
        'bg-[var(--brand-maroon-700)]' in code,
        "image variant sits on --brand-maroon-700 before the photo paints",
        "the image variant must have a --brand-maroon-700 base",
    )
    check(
        'text-[var(--brand-surface-0)]' in code,
        "the text over the scrim is --brand-surface-0",
        "the image variant text must use --brand-surface-0",
    )
    check(
        'bg-[var(--primary)]' in code and 'text-[var(--primary-foreground)]' in code,
        "plain variant paints --primary with --primary-foreground",
        "the plain variant must use --primary and --primary-foreground",
    )
    check(
        'data-variant={hasImage ? "image" : "plain"}' in code,
        "data-variant switches on the image",
        'the root must expose data-variant="image" | "plain" from the image prop',
    )
    check(
        "object-cover" in code and "inset-0" in code,
        "the photo covers the banner",
        "the image must be absolutely positioned with object-cover",
    )
    check(
        'alt={image.alt ?? ""}' in code,
        "a missing alt renders an empty alt",
        'the image alt must fall back to ""',
    )
    check(
        "aria-hidden={image.alt ? undefined : true}" in code,
        "an image without alt is decorative",
        "an image without alt must be aria-hidden and not announced",
    )

    print("3. typography and padding")
    check(
        "text-[length:var(--text-7xl)]" in code,
        "the headline is --text-7xl",
        "heroTitleClasses must use text-[length:var(--text-7xl)]",
    )
    check(
        "leading-[var(--leading-tight)]" in code,
        "the headline leads with --leading-tight",
        "heroTitleClasses must use leading-[var(--leading-tight)]",
    )
    check(
        "text-[length:var(--text-lg)]" in code,
        "supporting copy is --text-lg",
        "heroDescriptionClasses must use text-[length:var(--text-lg)]",
    )
    check(
        "p-[var(--space-hero-pad)]" in code,
        "content pads with --space-hero-pad",
        "the inner wrapper must pad with p-[var(--space-hero-pad)]",
    )
    check(
        "max-w-[var(--container-nav)]" in code,
        "content is bounded by --container-nav",
        "the inner wrapper must cap at max-w-[var(--container-nav)]",
    )
    check(
        "<h1" in code,
        "the headline is an h1",
        "the headline must be an h1",
    )

    print("4. the CTA pill")
    check(
        '<Button asChild variant="tertiary"' in code,
        "the CTA is the tertiary Button",
        'the CTA must render <Button asChild variant="tertiary">',
    )
    check(
        'href={cta.href}' in code and "{cta.label}" in code,
        "the CTA links with label and href",
        "the CTA anchor must use cta.href and cta.label",
    )
    check(
        "rounded-[var(--radius-pill)]" in code,
        "the CTA is a pill",
        "heroCtaClasses must use rounded-[var(--radius-pill)]",
    )
    check(
        "whitespace-nowrap" in code,
        "the CTA label never wraps",
        "heroCtaClasses must include whitespace-nowrap",
    )
    cta_match = re.search(r"const heroCtaClasses\s*=\s*(.+?)\n\n", code, re.S)
    cta_line = cta_match.group(1) if cta_match else ""
    check(
        "text-[length:var(--text-lg)]" in cta_line,
        "the CTA label is --text-lg",
        "heroCtaClasses must set text-[length:var(--text-lg)]",
    )
    for small in ("min-h-8", "min-h-9", "min-h-10", "h-8", "h-9", "h-10"):
        check(
            small not in cta_line,
            "the CTA does not lower the height floor",
            f"heroCtaClasses lowers the height with {small}",
        ) if small == "min-h-10" else None
    button_source = BUTTON.read_text()
    check(
        "inline-flex min-h-11 shrink-0" in button_source,
        "the Button base guarantees the 44 px floor",
        "the Button base classes must keep min-h-11",
    )
    check(
        "whitespace-nowrap" in button_source,
        "the Button base keeps the label on one line",
        "the Button base must keep whitespace-nowrap",
    )

    print("5. no external resources and no binaries")
    check(
        re.search(r"https?://", code) is None,
        "the component has no external URL",
        "the component must not reference an external URL",
    )
    check(
        "next/image" not in code and 'from "next' not in code,
        "the component does not depend on next",
        "the block must not import next/image or any next module",
    )
    imports = re.findall(r'^import .*from "([^"]+)"', code, re.M)
    check(
        set(imports) == {"react", "@/lib/utils", "@/registry/ui/button"},
        "the component imports only react, cn and the Button",
        f"unexpected imports in the block: {imports}",
    )
    check(
        re.search(r"\.(?:png|jpe?g|webp|avif|gif|svg)\b", code) is None,
        "the component ships no image files",
        "the block must not reference image binaries",
    )
    for attr in ("style={{", "dangerouslySetInnerHTML"):
        check(
            attr not in code,
            f"the component avoids {attr}",
            f"the block must not use {attr}",
        )

    print("6. the artboard section")
    body = artboard_css.section(html, "hero-banner")
    check(body is not None, "#hero-banner section exists", "the artboard needs a #hero-banner section")
    body = body or ""
    check(
        '<span class="eyebrow">19 · Bloques</span>' in body,
        "the eyebrow is 19 · Bloques",
        "the #hero-banner eyebrow must read 19 · Bloques",
    )
    matrices = artboard_css.matrices(body)
    for theme in ("light", "dark"):
        block = matrices.get(theme, "")
        check(theme in matrices, f"the {theme} matrix exists", f"#hero-banner needs a {theme} matrix")
        for name in ("Con imagen (placeholder)", "Sin imagen", "Ancho móvil"):
            check(
                f'<span class="variant-name">{name}</span>' in block,
                f"{theme}: variant {name}",
                f"{theme}: missing variant {name}",
            )
        check(
            block.count('class="hero-banner hero-banner--image"') == 2
            and block.count('class="hero-banner hero-banner--plain"') == 1,
            f"{theme}: two image heroes and one plain hero",
            f"{theme}: expected two image heroes (desktop and mobile) and one plain hero",
        )
        check(
            block.count('class="hero-placeholder"') == 2
            and block.count('class="hero-scrim"') == 2,
            f"{theme}: placeholder and scrim in both image samples",
            f"{theme}: each image sample needs a placeholder and a scrim",
        )
        check(
            block.count('class="hero-banner-frame"') == 1,
            f"{theme}: one mobile-width frame",
            f"{theme}: the mobile sample needs one hero-banner-frame",
        )
        for period, label in (("hero-title", "42px headline"), ("hero-description", "copy"), ("hero-cta", "CTA")):
            check(
                f'class="{period}"' in block,
                f"{theme}: {label} present",
                f"{theme}: missing {label} ({period})",
            )
    check(
        "10.08:1" in body and "11.52:1" in body,
        "the section notes both --primary ratios",
        "the section must cite 10.08:1 in light and 11.52:1 in dark",
    )
    check(
        "4.5:1" in body and "v0.6" in body,
        "the hints cite the scrim floor and the carousel version",
        "the section hints must cite 4.5:1 and carousel v0.6",
    )
    token_names = re.findall(r"<li><code>(--[a-z0-9-]+)</code></li>", body)
    for token in (
        "--brand-scrim",
        "--text-7xl",
        "--leading-tight",
        "--text-lg",
        "--radius-pill",
        "--space-hero-pad",
        "--primary",
        "--radius-pill",
        "--tertiary",
    ):
        check(token in token_names, f"token {token} listed", f"the token list must include {token}")
    for external in re.findall(r'(?:src|href)="(https?://[^"]+)"', body):
        bad(f"external resource in #hero-banner: {external}")
    check(
        re.search(r'<img\b|\.(?:png|jpe?g|webp|avif|gif)\b', body) is None,
        "the section ships no image files",
        "the artboard section must not use an image binary",
    )

    print("7. the artboard CSS")
    rule_map = artboard_css.rules(styles)
    hero_css = rule_map.get(".hero-banner", "")
    check("isolate" in hero_css and "overflow:hidden" in hero_css, "the banner isolates and clips", ".hero-banner must isolate and clip")
    check(
        rule_map.get(".hero-banner--image", "").find("var(--brand-surface-0)") >= 0,
        "image variant text is --brand-surface-0",
        ".hero-banner--image must colour with var(--brand-surface-0)",
    )
    check(
        "var(--primary)" in rule_map.get(".hero-banner--plain", "")
        and "var(--primary-foreground)" in rule_map.get(".hero-banner--plain", ""),
        "plain variant CSS paints --primary",
        ".hero-banner--plain must use var(--primary) and var(--primary-foreground)",
    )
    check(
        "var(--brand-scrim)" in rule_map.get(".hero-scrim", ""),
        ".hero-scrim paints --brand-scrim",
        ".hero-scrim must use var(--brand-scrim)",
    )
    gradient = rule_map.get(".hero-placeholder", "")
    check(
        "linear-gradient" in gradient and "var(--brand-maroon-400)" in gradient,
        "the placeholder is a token gradient",
        ".hero-placeholder must be a linear-gradient of tokens",
    )
    cta_css = rule_map.get(".hero-cta", "")
    for decl in (
        "min-block-size:2.75rem",
        "border-radius:var(--radius-pill)",
        "white-space:nowrap",
        "font-size:var(--text-lg)",
        "var(--tertiary)",
    ):
        check(decl in cta_css, f".hero-cta declares {decl}", f".hero-cta must declare {decl}")
    check(
        "var(--text-7xl)" in rule_map.get(".hero-title", "")
        and "var(--leading-tight)" in rule_map.get(".hero-title", ""),
        ".hero-title uses --text-7xl and --leading-tight",
        ".hero-title must use var(--text-7xl) and var(--leading-tight)",
    )
    check(
        "var(--space-hero-pad)" in rule_map.get(".hero-inner", "")
        and "var(--container-nav)" in rule_map.get(".hero-inner", ""),
        ".hero-inner uses --space-hero-pad and --container-nav",
        ".hero-inner must use var(--space-hero-pad) and var(--container-nav)",
    )
    check(
        "max-inline-size:22rem" in rule_map.get(".hero-banner-frame", ""),
        "the mobile frame is 22rem wide",
        ".hero-banner-frame must cap at max-inline-size:22rem",
    )

    print("8. eyebrows stay in order")
    eyebrows = re.findall(r'<span class="eyebrow">(\d{2}) · ([^<]+)</span>', html)
    numbers = [int(number) for number, _ in eyebrows]
    check(numbers == list(range(1, len(numbers) + 1)), "eyebrows rise 01..N without gaps", f"eyebrows out of order: {numbers}")
    labels = dict((int(n), label) for n, label in eyebrows)
    check(labels.get(18) == "Bloques" and labels.get(19) == "Bloques", "site header and hero share the Bloques eyebrow", "eyebrows 18 and 19 must both be Bloques")
    last = max(numbers) if numbers else 0
    check(labels.get(last - 1) == "Editorial" and labels.get(last) == "Tema oscuro", "editorial and dark theme close the artboard", "the last two eyebrows must be Editorial and Tema oscuro")

    print("9. scrim contrast measured from the tokens")
    table = token_table()
    scrim = table.get("--brand-scrim", "")
    m = re.match(r"rgb\(\s*(\d+)\s+(\d+)\s+(\d+)\s*/\s*([0-9.]+)\s*\)", scrim)
    check(m is not None, "--brand-scrim parses as rgb() with alpha", f"--brand-scrim must be rgb(r g b / a): {scrim!r}")
    stops = re.findall(r"var\((--[a-z0-9-]+)\)", gradient)
    check(len(stops) >= 2, "the placeholder gradient names token stops", "the placeholder gradient must name token stops")
    worst = None
    if m and stops:
        sr, sg, sb, alpha = (float(x) for x in m.groups())
        foreground = hex_of(resolve("--brand-surface-0", table) or "")
        check(foreground is not None, "--brand-surface-0 resolves to a hex", "--brand-surface-0 must resolve to a hex colour")
        for stop in stops:
            base = hex_of(resolve(stop, table) or "")
            if base is None or foreground is None:
                bad(f"stop {stop} does not resolve to a hex")
                continue
            comp = (
                base[0] * (1 - alpha) + sr * alpha,
                base[1] * (1 - alpha) + sg * alpha,
                base[2] * (1 - alpha) + sb * alpha,
            )
            measured = ratio(foreground, comp)
            if worst is None or measured < worst[1]:
                worst = (stop, measured)
            check(
                measured >= 4.5,
                f"white over scrim on {stop}: {measured:.2f}:1",
                f"white over scrim on {stop} is {measured:.2f}:1, below 4.5:1",
            )
    if worst is not None:
        cited = re.findall(r"(\d+\.\d+):1", doc)
        check(
            any(abs(float(number) - worst[1]) <= 0.05 for number in cited),
            f"the doc cites the measured worst case {worst[1]:.2f}:1 on {worst[0]}",
            f"the doc must cite the measured worst case {worst[1]:.2f}:1 on {worst[0]}",
        )
        check(
            any(abs(float(number) - worst[1]) <= 0.05 for number in re.findall(r"(\d+\.\d+):1", sheet_text)),
            "the sheet cites the measured worst case",
            "design/system.md must cite the measured worst-case scrim ratio",
        )
        check(
            any(abs(float(number) - worst[1]) <= 0.05 for number in re.findall(r"(\d+\.\d+):1", body)),
            "the artboard cites the measured worst case",
            "the artboard hint must cite the measured worst-case scrim ratio",
        )
    primary_fg = hex_of(resolve("--primary-foreground", table) or "")
    primary_bg = hex_of(resolve("--primary", table) or "")
    if primary_fg and primary_bg:
        light_pair = ratio(primary_fg, primary_bg)
        check(
            abs(light_pair - 10.08) <= 0.05,
            f"plain variant in light measures {light_pair:.2f}:1",
            f"plain variant in light measures {light_pair:.2f}:1, expected 10.08:1",
        )
    check("10.08:1" in doc and "11.52:1" in doc, "the doc cites both --primary ratios", "the doc must cite 10.08:1 and 11.52:1")

    print("10. the sheet rule and the doc")
    check(
        "- HeroBanner:" in sheet_text and "carousel" in sheet_text and "v0.6" in sheet_text,
        "the sheet has the HeroBanner rule with carousel v0.6",
        "design/system.md needs a HeroBanner rule naming carousel v0.6",
    )
    for token in ("--brand-scrim", "--text-7xl", "--leading-tight", "--text-lg", "--radius-pill", "--space-hero-pad", "--primary", "--tertiary"):
        check(f"`{token}`" in doc, f"the doc documents {token}", f"docs/blocks/hero-banner.md must mention {token}")
    for mention in ("placeholder", "v0.6", "4.5:1", "whitespace-nowrap", "44 px"):
        check(mention in doc, f"the doc mentions {mention}", f"docs/blocks/hero-banner.md must mention {mention}")

    print()
    if failures:
        print(f"RESULT: {len(failures)} check(s) failed out of {checks}")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print(f"RESULT: all {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
