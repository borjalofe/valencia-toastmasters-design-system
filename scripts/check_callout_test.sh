#!/usr/bin/env sh
# Contract test for scripts/check_callout.py. Every case runs on a copy in a
# scratch directory, never on the working tree.
set -u

root=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT INT TERM

pass=0
fail=0

reset_copy() {
  rm -rf "$work/repo"
  mkdir -p "$work/repo"
  cp -R "$root/registry" "$root/design" "$root/scripts" "$root/docs" "$root/preset" "$root/package.json" "$work/repo/"
}

edit() {
  sed -i -e "$2" "$work/repo/$1"
}

run() {
  (cd "$work/repo" && python3 scripts/check_callout.py) 2>&1
}

report() {
  if [ "$1" = 0 ]; then
    pass=$((pass + 1))
    printf 'PASS  %s\n' "$2"
  else
    fail=$((fail + 1))
    printf 'FAIL  %s\n' "$2"
  fi
}

expect() {
  out=$(run)
  status=$?
  if [ "$status" = "$1" ] && printf '%s\n' "$out" | grep -qF -- "$2"; then
    report 0 "$2"
  else
    report 1 "$2 (status $status, wanted $1)"
    printf '%s\n' "$out" | tail -n 5 | sed 's/^/      /'
  fi
}

expect_ok() {
  out=$(run)
  status=$?
  if [ "$status" = 0 ] && printf '%s\n' "$out" | grep -qE '^RESULT: all [0-9]+ checks passed$' && ! printf '%s\n' "$out" | grep -q 'FAIL'; then
    report 0 "the shipped callout contract passes"
  else
    report 1 "the shipped callout contract passes (status $status)"
    printf '%s\n' "$out" | tail -n 5 | sed 's/^/      /'
  fi
}

COMP=registry/blocks/callout/callout.tsx
HTML=design/system.html
DOC=docs/blocks/callout.md
SHEET=design/system.md
TOK=preset/tokens.css

reset_copy
expect_ok

reset_copy
edit "$COMP" 's|data-slot="callout"|role="alert" data-slot="callout"|'
expect 1 "the callout must not carry role or aria-live"

reset_copy
edit "$COMP" 's|rounded-md border p-4 text-sm|rounded-md p-4 text-sm|'
expect 1 "calloutClasses must be a clear surface with rounded-md border p-4 text-sm"

reset_copy
edit "$COMP" 's|border-l-4|border-l|g'
expect 1 "info must use border-l-4"

reset_copy
edit "$COMP" 's|border-l-\[var(--info)\]|border-l-[var(--info-surface)]|'
expect 1 "info must use border-l-[var(--info)]"

reset_copy
edit "$COMP" 's|bg-\[var(--warning)\]|bg-[var(--background)]|'
expect 1 "warning must use border-[var(--warning)], bg-[var(--warning)] and text-[var(--warning-foreground)]"

reset_copy
edit "$COMP" 's|text-\[var(--success-surface-foreground)\]|text-[var(--foreground)]|'
expect 1 "success must use border-[var(--success-surface)], bg-[var(--success-surface)] and text-[var(--success-surface-foreground)]"

reset_copy
edit "$COMP" 's|bg-\[var(--highlight)\]|bg-[var(--highlight-strong)]|'
expect 1 "highlight must use border-[var(--highlight)], bg-[var(--highlight)] and text-[var(--highlight-foreground)]"

reset_copy
edit "$COMP" 's|border-l-\[var(--highlight-strong)\]|border-l-[var(--highlight)]|'
expect 1 "highlight must use border-l-[var(--highlight-strong)]"

reset_copy
edit "$COMP" 's|data-variant={variant}|data-variant={variant} onDismiss={() => {}}|'
expect 1 "the callout must not take an onDismiss handler"

reset_copy
edit "$COMP" 's|export function Callout({|setTimeout(() => {}, 0)\nexport function Callout({|'
expect 1 "the callout must not time out"

reset_copy
edit "$COMP" 's|"flex w-full flex-col gap-2 rounded-md border p-4 text-sm"|"flex w-full flex-col gap-2 rounded-md border p-[12px] text-sm"|'
expect 1 "the block must not contain loose pixel sizes"

reset_copy
edit "$COMP" 's|href={cta.href}|href="https://example.com"|'
expect 1 "the block must not reference an external URL"

reset_copy
edit "$COMP" 's|cta?: CalloutCta|cta: CalloutCta|'
expect 1 "CalloutProps must make cta optional"

reset_copy
python3 - "$work/repo/$COMP" <<'PY'
from pathlib import Path
p = Path(__import__("sys").argv[1]); s = p.read_text()
old = 'import type * as React from "react"'
assert s.count(old) == 1
p.write_text(s.replace(old, old + '\nimport { toast } from "sonner"'))
PY
expect 1 "unexpected imports in the block"

reset_copy
edit "$HTML" 's|21 · Bloques|21 · Callouts|'
expect 1 "the #callout eyebrow must read 21 · Bloques"

reset_copy
edit "$HTML" 's|class="btn btn-tertiary callout-cta"||g'
expect 1 "light must show info once with CTA and once without"

reset_copy
edit "$HTML" 's|class="callout-body"|class="callout-text"|g'
expect 1 "light info must render callout-title and callout-body"

reset_copy
edit "$HTML" 's|<div class="callout callout-info">|<div class="callout callout-info" role="alert">|'
expect 1 "the #callout samples must not carry role attributes"

reset_copy
edit "$HTML" 's|no se descarta|se descarta|g'
expect 1 "the #callout hint must say it is not dismissible"

reset_copy
edit "$HTML" 's|no lleva <code>role="alert"</code>|no lleva rol|'
expect 1 'the #callout hint must exclude role="alert"'

reset_copy
edit "$HTML" 's|<li><code>--warning-foreground</code></li>||'
expect 1 "the #callout token list must name --warning-foreground"

reset_copy
edit "$HTML" 's|23 · Tema oscuro|23 · Noche|'
expect 1 "the later eyebrows must read 21 Bloques, 22 Editorial, 23 Tema oscuro"

reset_copy
edit "$HTML" 's|border:1px solid|border:0|'
expect 1 ".callout must declare border:1px solid"

reset_copy
edit "$HTML" 's|border-inline-start:4px solid var(--info)|border-inline-start:0 solid var(--info)|'
expect 1 ".callout-info must declare border-inline-start:4px solid var(--info)"

reset_copy
edit "$SHEET" 's|^- Callout:|- Bloque:|'
expect 1 "design/system.md needs a Callout rule"

reset_copy
edit "$DOC" 's|.callout-info|.callinfo|g'
expect 1 "the doc must explain .callout-info"

reset_copy
edit "$DOC" 's|--highlight-strong||g'
expect 1 "the doc must list --highlight-strong"

reset_copy
edit "$TOK" 's|--info-surface-foreground:|--info-surface-ink:|g'
expect 1 "--info-surface-foreground must be declared in preset/tokens.css"

reset_copy
edit "$TOK" 's|--info-surface-foreground: #31708f|--info-surface-foreground: #ffffff|'
expect 1 "light info: --info-surface-foreground on --info-surface"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
