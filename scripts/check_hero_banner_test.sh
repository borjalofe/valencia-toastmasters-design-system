#!/usr/bin/env sh
# Contract test for scripts/check_hero_banner.py. Every case runs on a copy in a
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
  (cd "$work/repo" && python3 scripts/check_hero_banner.py) 2>&1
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
    report 0 "the shipped hero banner contract passes"
  else
    report 1 "the shipped hero banner contract passes (status $status)"
    printf '%s\n' "$out" | tail -n 5 | sed 's/^/      /'
  fi
}

COMP=registry/blocks/hero-banner/hero-banner.tsx
HTML=design/system.html
DOC=docs/blocks/hero-banner.md
SHEET=design/system.md

reset_copy
expect_ok

reset_copy
edit "$COMP" 's|<h1 data-slot="hero-title"|<h1 data-slot="hero-title" data-autoplay="true"|'
expect 1 "component mentions autoplay"

reset_copy
edit "$COMP" 's|bg-\[var(--brand-scrim)\]|bg-black/50|'
expect 1 "the scrim must paint bg-[var(--brand-scrim)]"

reset_copy
python3 - "$work/repo/$COMP" <<'PY'
from pathlib import Path
p = Path(__import__("sys").argv[1]); s = p.read_text()
old = 'data-slot="hero-scrim"\n            aria-hidden="true"'
assert s.count(old) == 1
p.write_text(s.replace(old, 'data-slot="hero-scrim"'))
PY
expect 1 "the scrim must carry aria-hidden"

reset_copy
edit "$COMP" 's|text-\[var(--brand-surface-0)\]|text-white|g'
expect 1 "the image variant text must use --brand-surface-0"

reset_copy
edit "$COMP" 's|bg-\[var(--primary)\]|bg-white|'
expect 1 "the plain variant must use --primary and --primary-foreground"

reset_copy
edit "$COMP" 's|text-\[length:var(--text-7xl)\]|text-6xl|'
expect 1 "heroTitleClasses must use text-[length:var(--text-7xl)]"

reset_copy
edit "$COMP" 's|leading-\[var(--leading-tight)\]|leading-none|'
expect 1 "heroTitleClasses must use leading-[var(--leading-tight)]"

reset_copy
edit "$COMP" 's|p-\[var(--space-hero-pad)\]|p-6|'
expect 1 "the inner wrapper must pad with p-[var(--space-hero-pad)]"

reset_copy
edit "$COMP" 's|max-w-\[var(--container-nav)\]|max-w-4xl|'
expect 1 "the inner wrapper must cap at max-w-[var(--container-nav)]"

reset_copy
edit "$COMP" 's|variant="tertiary"|variant="default"|'
expect 1 "the CTA must render <Button asChild variant=\"tertiary\">"

reset_copy
edit "$COMP" 's|rounded-\[var(--radius-pill)\]|rounded-md|'
expect 1 "heroCtaClasses must use rounded-[var(--radius-pill)]"

reset_copy
edit "$COMP" 's|whitespace-nowrap||g'
expect 1 "heroCtaClasses must include whitespace-nowrap"

reset_copy
edit "$COMP" 's|href={cta.href}|href="https://example.com"|'
expect 1 "the component must not reference an external URL"

reset_copy
python3 - "$work/repo/$COMP" <<'PY'
from pathlib import Path
p = Path(__import__("sys").argv[1]); s = p.read_text()
old = 'import { Button } from "@/registry/ui/button"'
assert s.count(old) == 1
p.write_text(s.replace(old, old + '\nimport Image from "next/image"'))
PY
expect 1 "unexpected imports in the block"

reset_copy
edit "$COMP" 's|alt={image.alt ?? ""}|alt={image.alt}|'
expect 1 "the image alt must fall back to"

reset_copy
edit "$HTML" 's|19 · Bloques|19 · Heroes|'
expect 1 "the #hero-banner eyebrow must read 19 · Bloques"

reset_copy
edit "$HTML" 's|<span class="variant-name">Ancho móvil</span>|<span class="variant-name">Móvil</span>|'
expect 1 "missing variant Ancho móvil"

reset_copy
edit "$HTML" 's|var(--brand-navy-600) 55%|var(--brand-nope-600) 55%|'
expect 1 "stop --brand-nope-600 does not resolve to a hex"

reset_copy
edit "$HTML" 's|href="#">Inscribirme</a>|href="https://example.com">Inscribirme</a>|'
expect 1 "external resource in #hero-banner"

reset_copy
edit "$HTML" 's|min-block-size:2.75rem|min-block-size:2rem|'
expect 1 ".hero-cta must declare min-block-size:2.75rem"

reset_copy
edit "$HTML" 's|var(--brand-scrim)|var(--brand-maroon-400)|g'
expect 1 ".hero-scrim must use var(--brand-scrim)"

reset_copy
edit "$HTML" 's|var(--brand-navy-600) 55%|var(--brand-surface-0) 55%|'
expect 1 "below 4.5:1"

reset_copy
edit "$DOC" 's|13.80:1|12.00:1|'
expect 1 "the doc must cite the measured worst case"

reset_copy
edit "$DOC" 's|4.5:1||'
expect 1 "docs/blocks/hero-banner.md must mention 4.5:1"

reset_copy
edit "$SHEET" 's|- HeroBanner:|- Banner:|'
expect 1 "design/system.md needs a HeroBanner rule naming carousel v0.6"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
