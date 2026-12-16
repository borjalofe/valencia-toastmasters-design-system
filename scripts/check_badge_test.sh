#!/usr/bin/env sh
# Contract test for scripts/check_badge.py. Every case runs on a copy in a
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
  cp -R "$root/registry" "$root/design" "$root/scripts" "$root/preset" "$work/repo/"
}

edit() {
  sed -i -e "$2" "$work/repo/$1"
}

run() {
  (cd "$work/repo" && python3 scripts/check_badge.py) 2>&1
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

# expect <status> <substring>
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
    report 0 "the shipped badge contract passes"
  else
    report 1 "the shipped badge contract passes (status $status)"
    printf '%s\n' "$out" | tail -n 5 | sed 's/^/      /'
  fi
}

reset_copy
expect_ok

reset_copy; edit registry/ui/badge.tsx 's/ text-caption//'
expect 1 "base classes do not take --text-caption"

reset_copy; edit registry/ui/badge.tsx 's/ rounded-sm//'
expect 1 "base classes do not take --radius-sm"

reset_copy; edit registry/ui/badge.tsx 's/inline-flex items-center/inline-flex items-center uppercase/'
expect 1 "the base classes uppercase every badge"

reset_copy; edit registry/ui/badge.tsx 's/bg-\[var(--brand-maroon-500)\]/bg-[var(--primary)]/'
expect 1 "variant default is missing bg-[var(--brand-maroon-500)]"

reset_copy; edit registry/ui/badge.tsx 's/text-\[var(--brand-surface-0)\]/text-[var(--foreground)]/'
expect 1 "variant default is missing text-[var(--brand-surface-0)]"

reset_copy; edit registry/ui/badge.tsx 's/text-\[var(--highlight-foreground)\]/text-[var(--brand-surface-0)]/'
expect 1 "variant highlight is missing text-[var(--highlight-foreground)]"

reset_copy; edit registry/ui/badge.tsx 's/border border-\[var(--border)\]/border border-[var(--input)]/'
expect 1 "variant outline is missing border-[var(--border)]"

reset_copy; edit registry/ui/badge.tsx 's/"border border-\[var(--border)\]/"bg-[var(--background)] border border-[var(--border)]/'
expect 1 "outline carries a background fill"

reset_copy; edit registry/ui/badge.tsx 's/^  default:/  primary:/'
expect 1 "variants are highlight, outline, primary, wanted default, highlight, outline"

reset_copy; edit registry/ui/badge.tsx 's/data-slot="badge"/data-slot="chip"/'
expect 1 "root declares data-slot=badge"

reset_copy; edit registry/ui/badge.tsx 's/<span/<button/; s/<\/span>/<\/button>/'
expect 1 "root is a span and not a button"

reset_copy; edit registry/ui/badge.tsx 's/{\.\.\.props}/onClick={() => {}} {...props}/'
expect 1 "component carries forbidden token(s): onClick"

reset_copy; edit registry/ui/badge.tsx 's/inline-flex items-center/inline-flex items-center hover:underline/'
expect 1 "component carries interactive class(es): hover:"

reset_copy; edit registry/ui/badge.tsx 's/text-\[var(--highlight-foreground)\]/text-[var(--highlight-strong)]/'
expect 1 "component carries forbidden token(s): highlight-strong"

reset_copy; edit registry/ui/badge.tsx 's/"uppercase tracking-caps"/"tracking-caps"/'
expect 1 "label style does not uppercase"

reset_copy; edit registry/ui/badge.tsx 's/"uppercase tracking-caps"/"uppercase"/'
expect 1 "label style does not take --tracking-caps"

reset_copy; edit registry/ui/badge.tsx 's/label \&\& badgeLabelClasses/badgeLabelClasses/'
expect 1 "the label style is not gated by the label prop"

reset_copy; edit registry/ui/badge.tsx 's/, badgeLabelClasses }/ }/'
expect 1 "exports are incomplete: badgeLabelClasses"

reset_copy; edit design/system.html 's/id="badge"/id="badges"/'
expect 1 "section #badge is missing"

reset_copy; edit design/system.html 's/class="badge badge-highlight"/class="badge badge-outline"/'
expect 1 "light: 0 highlight badge(s), wanted 2"

reset_copy; edit design/system.html 's/ badge-label//'
expect 1 "light: 0 label badge(s), wanted 1"

reset_copy; edit design/system.html 's|<span class="badge badge-default">Nuevo</span> <span class="badge badge-highlight">Destacado</span> <span class="badge badge-outline">Abierto</span></p></div></div>|Ninguno</p></div></div>|'
expect 1 "light: no badge inside a card"

reset_copy; edit design/system.html 's/\.badge{display:inline-flex; align-items:center; gap:\.25rem; border-radius:var(--radius-sm); padding:\.125rem \.5rem; font-size:var(--text-caption)/.badge{display:inline-flex; align-items:center; gap:.25rem; border-radius:var(--radius-sm); padding:.125rem .5rem; font-size:1rem/'
expect 1 ".badge does not take --text-caption"

reset_copy; edit design/system.html 's/\.badge-label{text-transform:uppercase; letter-spacing:var(--tracking-caps)}/.badge-label{text-transform:none; letter-spacing:var(--tracking-caps)}/'
expect 1 ".badge-label does not uppercase"

reset_copy; edit design/system.html 's/\.badge-label{text-transform:uppercase; letter-spacing:var(--tracking-caps)}/.badge-label{text-transform:uppercase; letter-spacing:normal}/'
expect 1 ".badge-label does not take --tracking-caps"

reset_copy; edit design/system.html 's/\.badge-highlight{background:var(--highlight)/.badge-highlight{background:var(--highlight-strong)/'
expect 1 "--highlight-strong is painted by .badge-highlight"

reset_copy; edit design/system.html 's/\.badge{display:inline-flex; align-items:center; gap:\.25rem;/.badge{display:inline-flex; align-items:center; text-transform:uppercase; gap:.25rem;/'
expect 1 "uppercase leaks to .badge"

reset_copy; edit scripts/verify_tokens.py '/dark badge maroon foreground on maroon/d'
expect 1 'verify_tokens does not declare ("dark badge maroon'

reset_copy; edit scripts/verify_tokens.py '/dark highlight-foreground on highlight/d'
expect 1 'verify_tokens does not declare ("dark highlight'

reset_copy; edit preset/tokens.css 's/--tracking-caps: 0.08em/--tracking-caps: 0.1em/'
expect 1 "--tracking-caps is not 0.08em"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
