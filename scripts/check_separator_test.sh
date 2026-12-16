#!/usr/bin/env sh
# Contract test for scripts/check_separator.py. Every case runs on a copy in a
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
  cp -R "$root/registry" "$root/design" "$root/scripts" "$root/preset" "$root/package.json" "$work/repo/"
}

edit() {
  sed -i -e "$2" "$work/repo/$1"
}

run() {
  (cd "$work/repo" && python3 scripts/check_separator.py) 2>&1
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
    report 0 "the shipped separator contract passes"
  else
    report 1 "the shipped separator contract passes (status $status)"
    printf '%s\n' "$out" | tail -n 5 | sed 's/^/      /'
  fi
}

reset_copy
expect_ok

reset_copy; edit registry/ui/separator.tsx '/@radix-ui\/react-separator/d'
expect 1 "component does not import @radix-ui/react-separator"

reset_copy; edit registry/ui/separator.tsx 's/      data-slot="separator"/      role="none"\n      data-slot="separator"/'
expect 1 "component writes a role of its own; Radix owns it"

reset_copy; edit registry/ui/separator.tsx 's/decorative = true,/decorative = false,/'
expect 1 "decorative does not default to true"

reset_copy; edit registry/ui/separator.tsx 's/orientation = "horizontal",/orientation = "vertical",/'
expect 1 "orientation does not default to horizontal"

reset_copy; edit registry/ui/separator.tsx 's/"shrink-0 bg-\[var(--border)\]",/"shrink-0",/'
expect 1 "component is missing bg-[var(--border)]"

reset_copy; edit registry/ui/separator.tsx 's/bg-\[var(--border)\]/bg-[var(--input)]/'
expect 1 "component uses --input; a separator is not a control edge"

reset_copy; edit registry/ui/separator.tsx 's/data-\[orientation=horizontal\]:h-px/data-[orientation=horizontal]:h-[2px]/'
expect 1 "component is missing data-[orientation=horizontal]:h-px"

reset_copy; edit registry/ui/separator.tsx 's/, separatorClasses }/ }/'
expect 1 "exports are incomplete: separatorClasses"

reset_copy; edit design/system.html 's/id="separator"/id="separators"/'
expect 1 "section #separator is missing"

reset_copy; edit design/system.html '0,/ role="none"/s// /'
expect 1 "light: 1 decorative separator(s), wanted 2"

reset_copy; edit design/system.html '0,/role="none"><\/div>/s//role="none" aria-orientation="horizontal"><\/div>/'
expect 1 "light: a decorative separator carries aria-orientation"

reset_copy; edit design/system.html 's/role="separator" aria-orientation="horizontal"/role="separator"/g'
expect 1 "light: the semantic horizontal separator lacks role=separator or aria-orientation=horizontal"

reset_copy; edit design/system.html '0,/role="separator" aria-orientation="vertical"/s//role="separator"/'
expect 1 "light: the semantic vertical separator lacks role=separator or aria-orientation=vertical"

reset_copy; edit design/system.html 's|^          <div class="separator separator-horizontal" role="separator"|          <div class="separator separator-horizontal" role="none"|'
expect 1 "light: no semantic separator inside a card"

reset_copy; edit design/system.html 's/\.separator{border:0; background:var(--border)}/.separator{border:0; background:var(--input)}/'
expect 1 ".separator does not paint --border"

reset_copy; edit design/system.html 's/\.separator-horizontal{inline-size:100%; block-size:1px}/.separator-horizontal{inline-size:100%; block-size:2px}/'
expect 1 ".separator-horizontal is not 1px tall"

reset_copy; edit design/system.html 's/\.separator-vertical{inline-size:1px;/.separator-vertical{inline-size:2px;/'
expect 1 ".separator-vertical is not 1px wide"

reset_copy; edit design/system.html 's/\.separator{border:0; background:var(--border)}/.separator{border:0; color:var(--input); background:var(--border)}/'
expect 1 "a separator rule mentions --input"

reset_copy; edit scripts/verify_tokens.py '/documented exception (decorative border/d'
expect 1 "verify_tokens no longer documents the decorative border exception"

reset_copy; edit scripts/verify_tokens.py '/passes 3:1, so the rule that it must not carry control boundaries is stale/d'
expect 1 "verify_tokens no longer fails when --border reaches 3:1"

reset_copy; edit preset/tokens.css 's|/\* decorative only: 1.51:1 \*/|/* decorative: 1.51:1 */|'
expect 1 "--border is no longer described as decorative only"

reset_copy; edit design/system.md 's/a decorative border is not a control border/a rule is a rule/'
expect 1 "the sheet lacks the decorative border against control border rule"

reset_copy; edit design/system.md 's/keeps that exception as a documented exception/keeps that exception/'
expect 1 "the sheet does not mention the documented verifier exception"

reset_copy; edit package.json '/@radix-ui\/react-separator/d'
expect 1 "package.json does not declare @radix-ui/react-separator"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
