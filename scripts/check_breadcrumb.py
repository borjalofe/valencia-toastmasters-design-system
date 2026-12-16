#!/usr/bin/env python3
"""Check the breadcrumb contract.

Rules (V01-17):
1. The component exports BreadcrumbList, BreadcrumbItem, BreadcrumbLink,
   BreadcrumbPage and BreadcrumbSeparator (plus the nav root and the visual
   ellipsis), and the list is an ordered list inside a nav landmark.
2. The last item is not a link: BreadcrumbPage renders a span, writes no href
   and carries aria-current="page".
3. Links use the three link states of the sheet: --link, --link-visited and
   --link-hover, with visited and hover variants on the anchor.
4. The separator is decorative and never announced: it renders a lucide-react
   ChevronRight inside an item with aria-hidden="true".
5. The artboard section `#breadcrumb` shows the full trail, the two-level trail
   and the collapsed mobile trail in both themes; each trail ends in the page
   item, every separator is aria-hidden, and one link of each state is visible.
6. Section CSS paints the three link states, with the visited rule before the
   hover rule so hover still wins on a visited link.
7. verify_tokens.py measures --link-visited on the page background in both
   themes, the token sheet keeps it at 6.16:1 on white, the sheet's rule carries
   the breadcrumb row and the generalisation note, and lucide-react is declared
   as a dependency.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from artboard_css import matrices, rules, section, styles_of  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COMPONENT = ROOT / "registry/ui/breadcrumb.tsx"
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


def body_of(text: str, name: str) -> str | None:
    """The body of one `function Name(...) {...}` declaration."""
    start = text.find(f"function {name}(")
    if start < 0:
        return None
    open_at = text.find(") {", start)
    close_at = text.find("\n}", open_at)
    if open_at < 0 or close_at < 0:
        return None
    return text[open_at : close_at + 2]


def check_component(path: Path) -> None:
    raw = path.read_text(encoding="utf-8")
    text = strip_comments(raw)

    print("1. Landmarks, list and exports")
    root_body = body_of(text, "Breadcrumb") or ""
    check("<nav" in root_body, "the root renders a nav landmark", "the root does not render a nav")
    check(
        'aria-label="Breadcrumb"' in root_body,
        "the nav carries a default aria-label",
        "the nav carries no default aria-label",
    )
    list_body = body_of(text, "BreadcrumbList") or ""
    check("<ol" in list_body, "the list is an ordered list", "the list is not an ol")
    item_body = body_of(text, "BreadcrumbItem") or ""
    check("<li" in item_body, "each item is a list item", "the item is not an li")
    block = re.search(r"^export \{([^}]*)\}", text, re.M | re.S)
    names = [name.strip() for name in block.group(1).split(",") if name.strip()] if block else []
    wanted = (
        "Breadcrumb",
        "BreadcrumbList",
        "BreadcrumbItem",
        "BreadcrumbLink",
        "BreadcrumbPage",
        "BreadcrumbSeparator",
        "BreadcrumbEllipsis",
        "breadcrumbLinkClasses",
    )
    missing = [name for name in wanted if name not in names]
    check(not missing, "exports the five parts plus the root and the ellipsis", f"exports are incomplete: {', '.join(missing)}")

    print("2. The current page is not a link")
    page_body = body_of(text, "BreadcrumbPage") or ""
    check("<span" in page_body, "the page item renders a span", "the page item does not render a span")
    check("<a" not in page_body, "the page item is not an anchor", "the page item renders an anchor")
    check("href" not in page_body, "the page item carries no href", "the page item carries an href")
    check(
        'aria-current="page"' in page_body,
        'the page item carries aria-current="page"',
        'the page item does not carry aria-current="page"',
    )

    print("3. Three link states")
    link_body = body_of(text, "BreadcrumbLink") or ""
    check("<a" in link_body, "the link renders an anchor", "the link does not render an anchor")
    classes = re.search(r"const breadcrumbLinkClasses\s*=\s*\"([^\"]*)\"", text)
    class_text = classes.group(1) if classes else ""
    for token in ("--link", "--link-visited", "--link-hover"):
        check(
            f"var({token})" in class_text,
            f"link classes carry {token}",
            f"link classes are missing {token}",
        )
    check("visited:" in class_text, "the visited variant is on the anchor", "link classes lack a visited variant")
    check("hover:" in class_text, "the hover variant is on the anchor", "link classes lack a hover variant")

    print("4. The separator is decorative")
    sep_body = body_of(text, "BreadcrumbSeparator") or ""
    check(
        "ChevronRight" in sep_body,
        "the separator renders the lucide ChevronRight icon",
        "the separator does not render ChevronRight",
    )
    check(
        'from "lucide-react"' in text and "ChevronRight" in text,
        "the icon comes from lucide-react",
        "the component does not import ChevronRight from lucide-react",
    )
    item_tag = re.search(r"<li\b[^>]*>", sep_body)
    opening = item_tag.group(0) if item_tag else ""
    check(
        'aria-hidden="true"' in opening,
        'the separator item carries aria-hidden="true"',
        'the separator item does not carry aria-hidden="true"',
    )
    check(
        'role="presentation"' in opening,
        "the separator item is presentational",
        "the separator item is not role=presentation",
    )
    check(
        "aria-label" not in sep_body,
        "the separator carries no accessible name",
        "the separator carries an aria-label and would be announced",
    )


def check_artboard(path: Path) -> None:
    html = path.read_text(encoding="utf-8")

    print("5. Artboard markup")
    body = section(html, "breadcrumb")
    check(body is not None, "section #breadcrumb exists", "section #breadcrumb is missing")
    if body is None:
        return

    themes = matrices(body)
    for theme in ("light", "dark"):
        sample = themes.get(theme)
        check(sample is not None, f"theme {theme} has a sample", f"theme {theme} has no sample")
        if sample is None:
            continue

        lists = re.findall(r'<ol class="breadcrumb-list">(.*?)</ol>', sample, re.S)
        check(len(lists) == 3, f"{theme}: three trails are shown", f"{theme}: {len(lists)} trail(s), wanted 3")

        names = re.findall(r'<span class="variant-name">([^<]+)</span>', sample)
        check(
            "Completa" in names and "Dos niveles" in names and any(name.startswith("Colapsada") for name in names),
            f"{theme}: the full, two-level and collapsed variants are named",
            f"{theme}: variant names are incomplete: {', '.join(names)}",
        )
        check(
            'class="breadcrumb-mobile"' in sample,
            f"{theme}: the collapsed trail sits in a narrow mobile frame",
            f"{theme}: the collapsed trail has no mobile frame",
        )

        for index, trail in enumerate(lists, start=1):
            items = re.findall(r'<li class="breadcrumb-item">(.*?)</li>', trail, re.S)
            last = items[-1] if items else ""
            check(
                'aria-current="page"' in last and "<a" not in last,
                f"{theme}: trail {index} ends in the non-link current page",
                f"{theme}: trail {index} does not end in a span with aria-current=page",
            )
            check(
                trail.count('aria-current="page"') == 1,
                f"{theme}: trail {index} announces one current page",
                f"{theme}: trail {index} announces {trail.count('aria-current=\"page\"')} current pages",
            )
            separators = re.findall(r'<li class="breadcrumb-separator"[^>]*>', trail)
            hidden = [item for item in separators if 'aria-hidden="true"' in item]
            check(
                len(separators) >= 1 and len(hidden) == len(separators),
                f"{theme}: trail {index} separators are decorative",
                f"{theme}: trail {index} has a separator that is not aria-hidden",
            )

        check(
            'class="breadcrumb-link is-visited"' in sample,
            f"{theme}: a visited link is shown",
            f"{theme}: no visited link sample",
        )
        check(
            'class="breadcrumb-link is-hover"' in sample,
            f"{theme}: a hover link is shown",
            f"{theme}: no hover link sample",
        )
        check(
            'class="breadcrumb-link"' in sample,
            f"{theme}: an unvisited link is shown",
            f"{theme}: no unvisited link sample",
        )

    print("6. Section CSS")
    found = rules(styles_of(html))
    link_rule = found.get(".breadcrumb-link", "")
    check("var(--link)" in link_rule, "the link paints --link", "the link does not paint --link")
    visited_rule = found.get(".breadcrumb-link:visited", "")
    check("var(--link-visited)" in visited_rule, "the visited link paints --link-visited", "the visited link does not paint --link-visited")
    hover_rule = found.get(".breadcrumb-link:hover", "")
    check("var(--link-hover)" in hover_rule, "the hovered link paints --link-hover", "the hovered link does not paint --link-hover")
    check(
        "var(--link-visited)" in found.get(".breadcrumb-link.is-visited", ""),
        "the visible visited sample paints --link-visited",
        "the visible visited sample does not paint --link-visited",
    )
    check(
        "var(--link-hover)" in found.get(".breadcrumb-link.is-hover", ""),
        "the visible hover sample paints --link-hover",
        "the visible hover sample does not paint --link-hover",
    )
    styles = styles_of(html)
    visited_at = styles.find(".breadcrumb-link:visited{")
    hover_at = styles.find(".breadcrumb-link:hover")
    check(
        visited_at >= 0 and hover_at > visited_at,
        "the visited rule comes before the hover rule, so hover still wins",
        "the hover rule does not come after the visited rule",
    )

    print("7. Tokens, sheet and dependency")
    verifier = VERIFY_TOKENS.read_text(encoding="utf-8")
    for pair in (
        '("link-visited on background", "link-visited", "background", 4.5)',
        '("dark link-visited on background", "link-visited", "background", 4.5)',
    ):
        check(pair in verifier, f"verify_tokens measures {pair}", f"verify_tokens does not measure {pair}")

    tokens = TOKENS.read_text(encoding="utf-8")
    check(
        "--link-visited: var(--brand-blue-500); /* 6.16:1 on white" in tokens,
        "the token sheet keeps --link-visited at 6.16:1 on white",
        "the token sheet no longer records --link-visited at 6.16:1 on white",
    )
    check(
        tokens.count("--link-visited:") >= 2,
        "--link-visited has a value in both themes",
        "--link-visited is not defined for both themes",
    )

    sheet = SHEET.read_text(encoding="utf-8")
    check(
        "- Breadcrumb:" in sheet,
        "the sheet carries the breadcrumb component rule",
        "the sheet has no breadcrumb rule",
    )
    check(
        'aria-current="page"' in sheet,
        "the breadcrumb rule states the current page marker",
        "the breadcrumb rule does not state aria-current=page",
    )
    check(
        "generalisation" in sheet and ":visited" in sheet,
        "the sheet keeps the generalisation note for --link-visited",
        "the sheet lacks the generalisation note for --link-visited",
    )

    package = PACKAGE.read_text(encoding="utf-8")
    check(
        '"lucide-react"' in package,
        "package.json declares lucide-react",
        "package.json does not declare lucide-react",
    )


def main() -> int:
    print(f"Checking {COMPONENT.relative_to(ROOT)}")
    check_component(COMPONENT)
    check_artboard(ARTBOARD)
    print()
    if failures:
        print(f"RESULT: {len(failures)} FAILED, {checks - len(failures)} passed")
        for failure in failures:
            print(f"  - {failure}")
        return 1
    print(f"RESULT: all {checks} checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
