#!/usr/bin/env sh
# The textarea contract is only worth what its failures are worth. Every case
# below breaks one rule on a copy of the shipped files and expects the check to
# say so: a check that stays green after a defect is a check that documents
# nothing. The working tree is never touched.
set -eu
cd "$(dirname "$0")/.."

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT INT TERM

work="$tmp/work"

pass=0
fail=0

reset_copy() {
  rm -rf "$work"
  mkdir -p "$work/scripts" "$work/registry/ui" "$work/design" "$work/preset"
  cp scripts/check_textarea.py scripts/field_contract.py scripts/control_height.py \
     scripts/artboard_css.py "$work/scripts/"
  cp registry/ui/textarea.tsx "$work/registry/ui/"
  cp design/system.html "$work/design/"
  cp preset/tokens.css "$work/preset/"
}

# edit <file> <sed-expression>: apply one breakage to the working copy.
edit() {
  sed -e "$2" "$work/$1" >"$work/edited"
  mv "$work/edited" "$work/$1"
}

# expect <expected-status> <expected-substring>: run the check on the copy.
expect() {
  if out=$(cd "$work" && python3 scripts/check_textarea.py 2>&1); then
    status=0
  else
    status=$?
  fi
  if [ "$status" = "$1" ] && printf '%s\n' "$out" | grep -qF -- "$2"; then
    pass=$((pass + 1))
    printf 'PASS  %s\n' "$2"
  else
    fail=$((fail + 1))
    printf 'FAIL  %s (status %s, wanted %s)\n' "$2" "$status" "$1"
    printf '%s\n' "$out" | tail -8 | sed 's/^/      /'
  fi
}

reset_copy
expect 0 "RESULT: all 48 checks passed"

reset_copy
edit registry/ui/textarea.tsx 's/"min-h-22 /"min-h-11 /'
expect 1 "under the 86 px minimum"

reset_copy
# The floor is read from the sheet, not written here: move the type scale and the
# same 88 px stops clearing three lines.
edit preset/tokens.css 's/--text-base: 1rem;/--text-base: 2rem;/'
expect 1 "under the 153 px minimum"

reset_copy
edit preset/tokens.css 's/--leading-normal: 1.4;/--leading-normal: normal;/'
expect 1 "the floor is read from them"

reset_copy
edit registry/ui/textarea.tsx 's/"resize-y",//'
expect 1 "no resize-y"

reset_copy
edit registry/ui/textarea.tsx 's/"resize-y",/"resize",/'
expect 1 "resizes in both directions"

reset_copy
edit registry/ui/textarea.tsx 's/"resize-y",/"resize-x",/'
expect 1 "horizontal resize tears the field out"

reset_copy
edit registry/ui/textarea.tsx 's/"resize-y",/"resize-y field-sizing-content",/'
expect 1 "autosize removes the floor and the internal scroll"

reset_copy
edit registry/ui/textarea.tsx 's/border-input/border-border/'
expect 1 "the border must not come from --border"

reset_copy
edit registry/ui/textarea.tsx 's/ focus-visible:outline-ring//'
expect 1 "no focus-visible:outline-ring"

reset_copy
edit registry/ui/textarea.tsx 's/text-base/text-sm/'
expect 1 "no text-base"

reset_copy
edit registry/ui/textarea.tsx 's/"resize-y",/"resize-y truncate",/'
expect 1 "the value must wrap, not truncate"

reset_copy
edit design/system.html 's/min-height:5.5rem/min-height:3rem/'
expect 1 "under the three-line minimum"

reset_copy
edit design/system.html 's/resize:vertical;/resize:both;/'
expect 1 "declares a resize that is not vertical"

reset_copy
edit design/system.html 's/resize:vertical;/resize:vertical; overflow:hidden;/'
expect 1 "hides the overflow, so long text has no scroll"

reset_copy
edit design/system.html 's/width:100%; min-height:5.5rem;/width:100%; height:3rem; min-height:5.5rem;/'
expect 1 "fixes a height, which caps the field"

reset_copy
edit design/system.html 's/\.textarea\[aria-invalid="true"\]{border-color:var(--destructive)}/.textarea[aria-invalid="true"]{border-radius:0}/'
expect 1 "does not set border-color to --destructive"

reset_copy
edit design/system.html 's/\.textarea:disabled{background:var(--muted)/.textarea:disabled{background:var(--background)/'
expect 1 "surface is not --muted"

reset_copy
# Only the dark matrix loses a sample name: a section-wide search would certify a
# theme it never read.
awk 'BEGIN{dark=0} /<section class="component-section" id="textarea"/{intarea=1} intarea && /<div class="matrix dark"/{dark=1} dark && !renamed && sub(/>deshabilitado</,">apagado<") {renamed=1} {print}' \
  "$work/design/system.html" >"$work/edited"
mv "$work/edited" "$work/design/system.html"
expect 1 "artboard: no sample named deshabilitado in dark"

reset_copy
sed -e 's/^  \.textarea{/  .no-textarea-rule{/' "$work/design/system.html" >"$work/edited"
mv "$work/edited" "$work/design/system.html"
expect 1 "no .textarea rule to measure"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
