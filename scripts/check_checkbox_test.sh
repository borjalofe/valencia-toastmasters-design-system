#!/usr/bin/env sh
# The checkbox contract is only worth what its failures are worth. Every case
# below breaks one rule on a copy of the shipped files and expects the check to
# say so: a check that stays green after a defect documents nothing. The working
# tree is never touched.
set -eu
cd "$(dirname "$0")/.."

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT INT TERM

work="$tmp/work"

pass=0
fail=0

reset_copy() {
  rm -rf "$work"
  mkdir -p "$work/scripts" "$work/registry/ui" "$work/design"
  cp scripts/check_checkbox.py scripts/field_contract.py scripts/control_height.py \
     scripts/artboard_css.py "$work/scripts/"
  cp registry/ui/checkbox.tsx "$work/registry/ui/"
  cp design/system.html "$work/design/"
  cp package.json "$work/"
}

# edit <file> <sed-expression>: apply one breakage to the working copy.
edit() {
  sed -e "$2" "$work/$1" >"$work/edited"
  mv "$work/edited" "$work/$1"
}

# expect <expected-status> <expected-substring>: run the check on the copy.
expect() {
  if out=$(cd "$work" && python3 scripts/check_checkbox.py 2>&1); then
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
    printf '%s\n' "$out" | tail -n 8 | sed 's/^/      /'
  fi
}

# expect_ok: the shipped files pass every check. The count in the summary is
# free, so adding a check does not break the baseline, but the summary must keep
# its shape, name a positive count and show no failed check.
expect_ok() {
  if out=$(cd "$work" && python3 scripts/check_checkbox.py 2>&1); then
    status=0
  else
    status=$?
  fi
  if [ "$status" = 0 ] &&
     printf '%s\n' "$out" | grep -qE '^RESULT: all [1-9][0-9]* checks passed$' &&
     ! printf '%s\n' "$out" | grep -q 'FAIL'; then
    pass=$((pass + 1))
    printf 'PASS  %s\n' "the shipped files pass and the summary names the count"
  else
    fail=$((fail + 1))
    printf 'FAIL  %s (status %s, wanted 0)\n' "the shipped files pass and the summary names the count" "$status"
    printf '%s\n' "$out" | tail -n 8 | sed 's/^/      /'
  fi
}

reset_copy
expect_ok

# 1. The hit target is the root, not the mark: 44 px floor, no fixed height.
reset_copy
edit registry/ui/checkbox.tsx 's/min-h-11 /min-h-9 /'
expect 1 "component root: floor 36 px, under the 44 px minimum"

reset_copy
edit registry/ui/checkbox.tsx 's/"group inline-flex/"group h-11 inline-flex/'
expect 1 "component root: fixes 44 px of height, so the touch target is not a floor"

# 2. The mark stays inside the target and never becomes it.
reset_copy
edit registry/ui/checkbox.tsx 's/"flex size-\[18px\]/"flex min-h-11 size-[18px]/'
expect 1 "component box: declares a floor, so the mark became the touch target"

# 3. The boundary is --input, never the decorative --border.
reset_copy
edit registry/ui/checkbox.tsx 's/border-input bg-background/border-border bg-background/'
expect 1 "the border must not come from --border"

# 4. Focus is one ring on --ring and it is never switched off.
reset_copy
edit registry/ui/checkbox.tsx 's/ focus-visible:outline-ring//'
expect 1 "component root: no focus-visible:outline-ring"

reset_copy
edit registry/ui/checkbox.tsx 's/"group inline-flex/"group outline-none inline-flex/'
expect 1 "the outline must never be switched off"

# 5. The box takes --radius-sm and fills with --primary in both checked states.
reset_copy
edit registry/ui/checkbox.tsx 's/rounded-sm border/rounded-md border/'
expect 1 "component box: no rounded-sm"

reset_copy
edit registry/ui/checkbox.tsx 's/ group-data-\[state=indeterminate\]:bg-primary//'
expect 1 "component box: no group-data-[state=indeterminate]:bg-primary"

reset_copy
edit registry/ui/checkbox.tsx 's/ group-data-\[state=checked\]:bg-primary//'
expect 1 "component box: no group-data-[state=checked]:bg-primary"

# 6. Disabled is the muted pair, by specificity and not by opacity.
reset_copy
edit registry/ui/checkbox.tsx 's/ group-data-\[disabled\]:bg-muted//'
expect 1 "component box: no group-data-[disabled]:bg-muted"

reset_copy
edit registry/ui/checkbox.tsx 's/"group inline-flex/"group opacity-50 inline-flex/'
expect 1 "disabled is the muted pair, never transparency"

# 7. The state belongs to Radix, and the mixed glyph is a dash.
reset_copy
edit registry/ui/checkbox.tsx 's/data-slot="checkbox-box"/aria-checked="false" data-slot="checkbox-box"/'
expect 1 "component: declares its own aria-checked"

reset_copy
edit registry/ui/checkbox.tsx 's|group-data-\[state=indeterminate\]/indicator:block||'
expect 1 "component: the indeterminate state shares the check mark"

reset_copy
edit registry/ui/checkbox.tsx 's|from "@radix-ui/react-checkbox"|from "@radix-ui/react-slot"|'
expect 1 "component: no @radix-ui/react-checkbox import"

# 8. The artboard ships the five states in both themes and announces mixed.
reset_copy
edit design/system.html 's/con foco/con anillo/g'
expect 1 "artboard: no sample named con foco in light"

reset_copy
edit design/system.html 's/aria-checked="mixed"/aria-checked="true"/'
expect 1 'artboard: no aria-checked="mixed" in light'

reset_copy
edit design/system.html 's/for="cb-mixed"/for="cb-nowhere"/'
expect 1 'artboard: for="cb-nowhere" points at no id in the section'

reset_copy
edit design/system.html 's/<section class="component-section" id="checkbox">/<section class="component-section" id="inputs">/'
expect 1 'artboard: no <section class="component-section" id="checkbox">'

# 9. The section CSS states the 44 px target, the 8 px gap, the box, the ring
# and the disabled pair.
reset_copy
edit design/system.html 's/\.checkbox-row{display:flex; align-items:center; gap:.5rem}/.checkbox-row{display:flex; align-items:center; gap:.25rem}/'
expect 1 "artboard .checkbox-row: gap 4 px, under the 8 px minimum"

reset_copy
edit design/system.html 's/min-inline-size:2.75rem; min-block-size:2.75rem/min-inline-size:2.25rem; min-block-size:2.75rem/'
expect 1 "artboard .checkbox-control: hit target 36 px, under the 44 px minimum"

reset_copy
edit design/system.html 's/\.checkbox-control:focus-visible,\.checkbox-control\.is-focused{outline:3px/.checkbox-control:focus-visible,.checkbox-control.is-focused{outline:2px/'
expect 1 "artboard .checkbox-control:focus-visible: does not draw the 3 px --ring ring"

reset_copy
edit design/system.html 's/border-radius:var(--radius-sm); background:var(--background)/border-radius:var(--radius-md); background:var(--background)/'
expect 1 "artboard .checkbox-box: does not declare border-radius:var(--radius-sm)"

reset_copy
edit design/system.html 's/\.checkbox-control:disabled \.checkbox-box{border-color:var(--input); background:var(--muted); color:var(--muted-foreground)}/.checkbox-control:disabled .checkbox-box{border-color:var(--input); background:var(--background); color:var(--muted-foreground)}/'
expect 1 "artboard .checkbox-control:disabled .checkbox-box: does not declare background:var(--muted)"

reset_copy
edit design/system.html 's/\.checkbox-control\[aria-checked="mixed"\] \.checkbox-icon-dash{display:block}/.checkbox-control[aria-checked="mixed"] .checkbox-icon-dash{display:none}/'
expect 1 "artboard .checkbox-control[aria-checked=\"mixed\"] .checkbox-icon-dash: the mixed state does not show the dash"

printf '\n%d case(s), %d failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" -eq 0 ]
