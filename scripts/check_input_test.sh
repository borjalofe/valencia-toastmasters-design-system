#!/usr/bin/env sh
# The input contract is only worth what its failures are worth. Every case below
# breaks one rule on a copy of the shipped files and expects the check to say so:
# a check that stays green after a defect is a check that documents nothing.
set -eu
cd "$(dirname "$0")/.."

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT INT TERM

pass=0
fail=0

reset_copy() {
  rm -rf "$tmp/work"
  mkdir -p "$tmp/work/scripts" "$tmp/work/registry/ui" "$tmp/work/design"
  cp scripts/check_input.py scripts/control_height.py scripts/artboard_css.py scripts/field_contract.py "$tmp/work/scripts/"
  cp registry/ui/input.tsx "$tmp/work/registry/ui/"
  cp design/system.html "$tmp/work/design/"
}

# edit <file> <sed-expression>: apply one breakage to the working copy.
edit() {
  sed -e "$2" "$tmp/work/$1" >"$tmp/work/edited"
  mv "$tmp/work/edited" "$tmp/work/$1"
}

# expect <name> <expected-status> <expected-substring>
expect() {
  if out=$(cd "$tmp/work" && python3 scripts/check_input.py 2>&1); then
    status=0
  else
    status=$?
  fi
  if [ "$status" = "$2" ] && printf '%s\n' "$out" | grep -qF -- "$3"; then
    pass=$((pass + 1))
    printf 'PASS  %s\n' "$1"
  else
    fail=$((fail + 1))
    printf 'FAIL  %s (status %s, wanted %s and a line with: %s)\n' "$1" "$status" "$2" "$3"
    printf '%s\n' "$out" | sed 's/^/      /'
  fi
}

reset_copy
expect "the shipped input and artboard pass" 0 "RESULT: all 37 checks passed"

reset_copy
edit registry/ui/input.tsx 's/min-h-11/min-h-[34px]/'
expect "a 34 px floor fails" 1 "floor 34 px, under the 44 px minimum"

reset_copy
edit registry/ui/input.tsx 's/border-input/border-border/'
expect "a border on --border fails" 1 "no border-input"

reset_copy
edit registry/ui/input.tsx 's/"placeholder:text-muted-foreground",//'
expect "an unstyled placeholder fails" 1 "no placeholder:text-muted-foreground"

reset_copy
edit registry/ui/input.tsx 's/"aria-invalid:border-destructive",//'
expect "an invalid state with no border change fails" 1 "no aria-invalid:border-destructive"

reset_copy
edit registry/ui/input.tsx 's/aria-invalid:border-destructive/aria-invalid:border-destructive aria-invalid:outline-none/'
expect "an invalid state that kills the ring fails" 1 "the outline must never be switched off"

reset_copy
edit registry/ui/input.tsx 's/disabled:bg-muted //'
expect "a disabled state with no --muted surface fails" 1 "no disabled:bg-muted"

reset_copy
edit registry/ui/input.tsx 's/min-h-11/min-h-11 h-10/'
expect "a fixed height beside the floor fails" 1 "fixes 40 px of height"

reset_copy
edit registry/ui/input.tsx 's/rounded-md /rounded-md truncate /'
expect "truncation fails" 1 "the value must wrap, not truncate"

reset_copy
edit design/system.html 's/variant-name">inválido/variant-name">roto/g'
expect "an artboard with no invalid sample fails" 1 "no sample named inválido"
# Only the dark matrix loses the state name: the check must read each theme.
awk 'BEGIN{dark=0} /<section class="component-section" id="input"/{ininput=1} ininput && /<div class="matrix dark"/{dark=1} dark && !renamed && sub(/variant-name">deshabilitado/,"variant-name\">apagado") {renamed=1} {print}' \
  "$tmp/work/design/system.html" >"$tmp/work/edited"
mv "$tmp/work/edited" "$tmp/work/design/system.html"
expect "only the dark matrix loses the state name" 1 "artboard: no sample named deshabilitado in dark"


reset_copy
edit design/system.html 's|width:100%; min-height:2.75rem;|width:100%; height:2.5rem;|'
expect "an artboard that fixes the height fails" 1 "fixes a height"

reset_copy
edit design/system.html 's|.input\[aria-invalid="true"\]{border-color:var(--destructive)}|.input[aria-invalid="true"]{border-color:var(--destructive); outline:none}|'
expect "an invalid rule that touches the outline fails" 1 "touches the outline"

reset_copy
edit design/system.html 's|.input:disabled{background:var(--muted); color:var(--muted-foreground); cursor:not-allowed}|.input:disabled{cursor:not-allowed}|'
expect "a disabled rule with no --muted surface fails" 1 "surface is not --muted"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = "0" ]
