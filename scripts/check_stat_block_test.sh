#!/usr/bin/env sh
# Contract test for scripts/check_stat_block.py. Every case runs on a copy in a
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
  (cd "$work/repo" && python3 scripts/check_stat_block.py) 2>&1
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
    report 0 "the shipped stat block contract passes"
  else
    report 1 "the shipped stat block contract passes (status $status)"
    printf '%s\n' "$out" | tail -n 5 | sed 's/^/      /'
  fi
}

COMP=registry/blocks/stat-block/stat-block.tsx
HTML=design/system.html
DOC=docs/blocks/stat-block.md
SHEET=design/system.md
TOK=preset/tokens.css

reset_copy
expect_ok

reset_copy
edit "$COMP" 's|export function StatBlock|setInterval(() => {}, 1000)\nexport function StatBlock|'
expect 1 "the block must not use setInterval"

reset_copy
edit "$COMP" 's|{item.value}|{Number(item.value).toLocaleString()}|'
expect 1 "the block must not call toLocaleString"

reset_copy
edit "$COMP" 's|text-\[length:var(--text-7xl)\]|text-5xl|'
expect 1 "statValueClasses must use text-[length:var(--text-7xl)]"

reset_copy
edit "$COMP" 's|font-\[family-name:var(--font-display)\]|font-sans|'
expect 1 "statValueClasses must use font-[family-name:var(--font-display)]"

reset_copy
edit "$COMP" 's| block text-sm tracking-wide break-words| block text-base tracking-wide break-words|'
expect 1 "statLabelClasses must use text-sm"

reset_copy
edit "$COMP" 's|tracking-wide|tracking-tight|'
expect 1 "statLabelClasses must use tracking-wide"

reset_copy
edit "$COMP" 's|border-\[var(--primary)\]|border-[var(--border)]|'
expect 1 "statCellClasses must use border-t border-[var(--primary)]"

reset_copy
edit "$COMP" 's|"min-w-0 | "|'
expect 1 "statCellClasses must include min-w-0"

reset_copy
edit "$COMP" 's| break-words||'
expect 1 "statLabelClasses must include break-words"

reset_copy
edit "$COMP" 's|md:grid-cols-2|md:grid-cols-1|'
expect 1 "the grid must use md:grid-cols-2"

reset_copy
edit "$COMP" 's|lg:grid-cols-3|lg:grid-cols-2|'
expect 1 "the grid must use lg:grid-cols-3"

reset_copy
edit "$COMP" 's|right: "text-right"|right: "text-left"|'
expect 1 "alignClasses must map left to text-left and right to text-right"

reset_copy
edit "$COMP" 's|"min-w-0 | "p-[12px] |'
expect 1 "the block must not contain loose pixel sizes"

reset_copy
edit "$COMP" 's|{item.label}|{item.label}<a href="https://example.com">x</a>|'
expect 1 "the block must not reference an external URL"

reset_copy
python3 - "$work/repo/$COMP" <<'PY'
from pathlib import Path
p = Path(__import__("sys").argv[1]); s = p.read_text()
old = 'import type * as React from "react"'
assert s.count(old) == 1
p.write_text(s.replace(old, old + '\nimport Image from "next/image"'))
PY
expect 1 "unexpected imports in the block"

reset_copy
edit "$HTML" 's|20 · Bloques|20 · Stats|'
expect 1 "the #stat-block eyebrow must read 20 · Bloques"

reset_copy
edit "$HTML" 's|stat-block--three|stat-block--single|g'
expect 1 "light must show stat-block--three"

reset_copy
edit "$HTML" 's|la celda lleva <code>min-w-0</code>, la etiqueta <code>break-words</code>|la celda se ajusta|'
expect 1 "the #stat-block hint must mention min-w-0 and break-words"

reset_copy
edit "$HTML" 's|+12.000|+99|g'
expect 1 "light must show the long figure +12.000"

reset_copy
edit "$HTML" 's|repeat(2,minmax(0,1fr))|1fr|'
expect 1 ".stat-block--two must be two columns"

reset_copy
edit "$HTML" 's|; overflow-wrap:anywhere||'
expect 1 ".stat-label must declare overflow-wrap:anywhere"

reset_copy
edit "$SHEET" 's|^- StatBlock:|- Dato:|'
expect 1 "design/system.md needs a StatBlock rule"

reset_copy
edit "$DOC" 's|.stat-block-l|.statblock-l|g'
expect 1 "the doc must map .stat-block-l"

reset_copy
edit "$DOC" 's|--font-display||g'
expect 1 "the doc must list --font-display"

reset_copy
edit "$TOK" 's|--space-grid-gutter:|--space-grid-gap:|'
expect 1 "--space-grid-gutter must be declared in preset/tokens.css"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
