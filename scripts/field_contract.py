#!/usr/bin/env python3
"""The field contract shared by the single-line and the multi-line field.

`input` and `textarea` are two shapes of one contract: the same boundary token,
the same focus ring, the same invalid border that leaves the ring alone, the same
disabled pair, and a floor instead of a fixed height. A form where the two draw
different edges is a form with two contracts, so the rules live here once and both
checks call them.

This module answers only the questions both fields share. Anything that belongs to
one shape — `resize` here, nothing there — stays in that shape's check.

Rules:
  1. The boundary is `--input`: `border-input` present, `border-border` absent.
     `--border` is decorative and does not reach 3:1 against the page.
  2. The surface is `--background`, the placeholder `--muted-foreground`.
  3. Focus is one ring: `outline-3`, `outline-offset-2`, `outline-ring`, and
     nothing in the component turns the outline off.
  4. `aria-invalid` changes the border to `--destructive` and nothing else.
  5. `disabled` uses `--muted` for the surface and `--muted-foreground` for text.
  6. The floor is `min-h` at 44 px or more, with no fixed height and no utility
     that clips the value: the field grows with its content, not truncates it.
"""

from __future__ import annotations

import re

from control_height import FLOOR_PX, scan

REQUIRED = (
    ("border-input", "the rest border is --input, never --border"),
    ("bg-background", "the field surface is --background"),
    ("text-base", "the text size is --text-base, the size the floor was set for"),
    ("placeholder:text-muted-foreground", "the placeholder is --muted-foreground"),
    ("focus-visible:outline-3", "focus draws a 3 px ring"),
    ("focus-visible:outline-offset-2", "the ring sits 2 px off the border box"),
    ("focus-visible:outline-ring", "the ring uses --ring"),
    ("aria-invalid:border-destructive", "invalid moves the border to --destructive"),
    ("disabled:bg-muted", "disabled uses the --muted surface"),
    ("disabled:text-muted-foreground", "disabled text is --muted-foreground on --muted"),
)
FORBIDDEN = (
    ("border-border", "the border must not come from --border, which fails 3:1"),
    ("outline-none", "the outline must never be switched off"),
    ("outline-0", "the outline must never be switched off"),
    ("truncate", "the value must wrap, not truncate"),
    ("line-clamp", "the value must wrap, not clamp"),
    ("overflow-hidden", "a hidden overflow clips the value"),
    ("whitespace-nowrap", "nowrap forces the value onto one clipped line"),
)
STRING = re.compile(r'"((?:[^"\\]|\\.)*)"')


def class_string(source: str) -> str:
    """The class literals of a component, joined into one searchable string."""
    return " ".join(STRING.findall(source))


def check_field(
    source: str,
    label: str,
    ok,
    bad,
    required=REQUIRED,
    forbidden=FORBIDDEN,
    floor_px: int = FLOOR_PX,
    floor_reason: str = "a long value would be clipped",
) -> None:
    """Report the shared field rules for one component source."""
    classes = class_string(source)
    tokens = classes.split()

    for token, reason in required:
        if token in tokens:
            ok(f"{label}: {token} — {reason}")
        else:
            bad(f"{label}: no {token} — {reason}")

    for token, reason in forbidden:
        offenders = [entry for entry in tokens if entry.split(":")[-1].startswith(token)]
        if offenders:
            bad(f"{label}: {', '.join(offenders)} — {reason}")
        else:
            ok(f"{label}: no {token} — {reason}")

    heights, problems = scan(classes)
    for problem in problems:
        bad(f"{label}: {problem}")
    fixed = [value for token, value in heights if not token.startswith("min-h-")]
    floors = [value for token, value in heights if token.startswith("min-h-")]
    if fixed:
        bad(f"{label}: fixes {min(fixed)} px of height, so {floor_reason}")
    else:
        ok(f"{label}: no fixed height, only a floor")
    if not floors:
        bad(f"{label}: declares no floor, so {floor_px} px is unproven")
    elif min(floors) < floor_px:
        bad(f"{label}: floor {min(floors)} px, under the {floor_px} px minimum")
    else:
        ok(f"{label}: floor of {max(floors)} px, at or above {floor_px} px")


def floors_of(source: str) -> list[int]:
    """The declared minimum heights of a component, in px."""
    heights, _ = scan(class_string(source))
    return [value for token, value in heights if token.startswith("min-h-")]
