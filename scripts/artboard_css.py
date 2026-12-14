"""Shared reading of the artboard's stylesheet.

Both the input check and the label check ask the same question of the same
`<style>` block: what does this selector declare? A second copy of that parser
would drift, and a check that answers a different question than its sibling is
worse than no check at all.
"""

from __future__ import annotations

import re


def styles_of(html: str) -> str:
    """The first `<style>` block of the artboard, without its tags."""
    return html.split("<style>", 1)[-1].split("</style>", 1)[0]


def rules(styles: str) -> dict[str, str]:
    """Every selector of the sheet mapped to its declarations.

    Grouped selectors count one by one: `.input:focus-visible,.input.is-focused`
    has to answer for both, or the twin sample would look undocumented.
    """
    found: dict[str, str] = {}
    # Comments are prose, not selectors: a comment line above a rule would be read
    # as part of its selector list and the rule would answer to a name nobody
    # wrote.
    styles = re.sub(r"/\*.*?\*/", "", styles, flags=re.S)
    for match in re.finditer(r"^\s*([^{}\n][^{}]*?)\s*\{([^}]*)\}", styles, re.M):
        for selector in match.group(1).split(","):
            found.setdefault(selector.strip(), match.group(2))
    return found


def section(html: str, slug: str) -> str | None:
    """One `component-section` of the artboard, from its marker to its close."""
    start = html.find(f'<section class="component-section" id="{slug}">')
    if start < 0:
        return None
    end = html.find("</section>", start)
    return html[start:end] if end < 0 else html[start:end]


def matrices(body: str) -> dict[str, str]:
    """The sample matrices of one section, keyed by `data-theme`.

    A sample that exists only in the light matrix is half a sample: the theme is
    part of the contract, so the checks ask each matrix separately instead of
    looking for the name anywhere in the section.
    """
    found: dict[str, str] = {}
    for match in re.finditer(
        r'<div class="matrix[^"]*" data-theme="([a-z]+)">(.*?)(?=<div class="matrix[^"]*" data-theme=|\Z)',
        body,
        re.S,
    ):
        found.setdefault(match.group(1), match.group(2))
    return found
