#!/usr/bin/env python3
"""Resolve a Tailwind height declaration to pixels.

Both `check_button.py` and `check_input.py` need the same answer to the same
question — how tall does this control declare itself to be — so the answer lives
here once. A second copy would drift, and a drifted copy is a check that lies.
"""

from __future__ import annotations

import re

FLOOR_PX = 44
# Tailwind's spacing scale: n is n * 0.25rem, and 1rem is 16px.
STEP_PX = 4

HEIGHT = re.compile(
    r"(min-h-\[[^\]]+\]|h-\[[^\]]+\]|size-\[[^\]]+\]"
    r"|min-h-\d+(?:\.\d+)?|h-\d+(?:\.\d+)?|size-\d+(?:\.\d+)?)"
)


def to_px(token: str) -> int | None:
    """Resolve one height class to a pixel height, or None when unreadable."""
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
    icon and is not a declaration about the control.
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
