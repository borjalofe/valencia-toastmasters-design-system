#!/usr/bin/env sh
# The radio group contract is only worth what its failures are worth. Every case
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
  cp scripts/check_radio_group.py scripts/field_contract.py scripts/control_height.py \
     scripts/artboard_css.py "$work/scripts/"
  cp registry/ui/radio-group.tsx "$work/registry/ui/"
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
  if out=$(cd "$work" && python3 scripts/check_radio_group.py 2>&1); then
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
  if out=$(cd "$work" && python3 scripts/check_radio_group.py 2>&1); then
    status=0
  else
    status=$?
  fi
  if [ "$status" = 0 ] &&
     printf '%s\n' "$out" | grep -qE '^RESULT: all [1-9][0-9]* checks passed$' &&
     ! printf '%s\n' "$out" | grep -q 'FAIL'; then
    pass=$((pass + 1))
    printf 'PASS  the shipped files pass\n'
  else
    fail=$((fail + 1))
    printf 'FAIL  the shipped files pass (status %s)\n' "$status"
    printf '%s\n' "$out" | tail -n 8 | sed 's/^/      /'
  fi
}

# 1. The touch target is a floor, never a fixed height.
reset_copy
edit registry/ui/radio-group.tsx 's/"group inline-flex min-h-11 /"group inline-flex min-h-9 /'
expect 1 'floor 36 px, under the 44 px minimum'

reset_copy
edit registry/ui/radio-group.tsx 's/"group inline-flex min-h-11 /"group h-11 inline-flex min-h-11 /'
expect 1 'fixes 44 px of height, so the touch target is not a floor'

reset_copy
edit registry/ui/radio-group.tsx 's/"group inline-flex min-h-11 /"group inline-flex /'
expect 1 'component root: declares no floor, so 44 px is unproven'

# 2. The circle stays smaller than the target.
reset_copy
edit registry/ui/radio-group.tsx 's/"flex size-\[18px\]/"flex min-h-11 size-[18px]/'
expect 1 'component mark: declares a floor, so the circle became the touch target'

reset_copy
edit registry/ui/radio-group.tsx 's/"flex size-\[18px\] shrink-0 items-center justify-center rounded-full/"flex size-[18px] shrink-0 items-center justify-center rounded-md/'
expect 1 'component mark: no rounded-full'

reset_copy
edit registry/ui/radio-group.tsx 's/"flex size-\[18px\]/"flex size-4/'
expect 1 'component mark: no size-[18px]'

# 3. The boundary and the fills name their tokens.
reset_copy
edit registry/ui/radio-group.tsx 's/border-input bg-background/border-border bg-background/'
expect 1 'component: border-border — the border must not come from --border, which fails 3:1'

reset_copy
edit registry/ui/radio-group.tsx 's/group-data-\[state=checked\]:border-primary/group-data-[state=checked]:border-input/'
expect 1 'component mark: no group-data-[state=checked]:border-primary'

reset_copy
edit registry/ui/radio-group.tsx 's/group-data-\[disabled\]:bg-muted"/group-data-[disabled]:bg-background"/'
expect 1 'component mark: no group-data-[disabled]:bg-muted'

reset_copy
edit registry/ui/radio-group.tsx 's/"size-2 rounded-full bg-primary"/"size-2 rounded-full bg-foreground"/'
expect 1 'component dot: no bg-primary'

reset_copy
edit registry/ui/radio-group.tsx 's/group-data-\[disabled\]:bg-muted-foreground/group-data-[disabled]:bg-muted/'
expect 1 'component dot: no group-data-[disabled]:bg-muted-foreground'

# 4. Focus is one ring and disabled is never opacity.
reset_copy
edit registry/ui/radio-group.tsx 's/ focus-visible:outline-ring//'
expect 1 'component root: no focus-visible:outline-ring'

reset_copy
edit registry/ui/radio-group.tsx 's/"group inline-flex min-h-11 /"group outline-none inline-flex min-h-11 /'
expect 1 'component: outline-none — the outline must never be switched off'

reset_copy
edit registry/ui/radio-group.tsx 's/"group inline-flex min-h-11 /"group opacity-50 inline-flex min-h-11 /'
expect 1 'component: opacity-50 — disabled is the muted pair, never transparency'

# 5. Radix keeps the keyboard; the type keeps the name.
reset_copy
edit registry/ui/radio-group.tsx 's|@radix-ui/react-radio-group|@radix-ui/react-slot|'
expect 1 'component: no @radix-ui/react-radio-group import'

reset_copy
edit registry/ui/radio-group.tsx 's/      data-slot="radio-group-item"/      data-slot="radio-group-item" onKeyDown={() => {}}/'
expect 1 'component: declares its own key handler, which competes with Radix'

reset_copy
edit registry/ui/radio-group.tsx 's/"aria-labelledby": string/"aria-labelledby"?: string/'
expect 1 'component: the group type does not require a name'

reset_copy
edit registry/ui/radio-group.tsx 's/RadioGroupPrimitive\.Indicator/RadioGroupPrimitive.Placeholder/g'
expect 1 'component: does not render RadioGroupPrimitive.Indicator'

reset_copy
edit registry/ui/radio-group.tsx 's/data-slot="radio-group-dot"/data-slot="dot"/g'
expect 1 'component: no radio-group-dot element to host the checked mark'

# 6. The artboard names every group and shows every state.
reset_copy
edit design/system.html 's/role="radiogroup"/role="group"/g'
expect 1 'artboard: the light matrix renders 0 radio groups, wanted 4'

reset_copy
edit design/system.html 's/aria-labelledby="rg-rest-l-name"/aria-labelledby="rg-nowhere"/'
expect 1 'artboard light group 1: aria-labelledby="rg-nowhere" names no label inside the group'

reset_copy
edit design/system.html 's/ aria-labelledby="rg-rest-l-name"//'
expect 1 'artboard light group 1: no aria-labelledby, so the group has no name'

reset_copy
edit design/system.html 's/for="rg-chosen-l-1"/for="rg-nowhere"/'
expect 1 'artboard light group 2: labels for ['"'"'rg-nowhere'"'"'] point nowhere'

reset_copy
edit design/system.html 's/id="rg-rest-l-1" tabindex="-1"/id="rg-rest-l-1" tabindex="0"/'
expect 1 '2 radios answer Tab, wanted exactly 1'

reset_copy
edit design/system.html 's/id="rg-rest-l-1" tabindex="-1"/id="rg-rest-l-1" tabindex="0"/; s/id="rg-rest-l-0" tabindex="0"/id="rg-rest-l-0" tabindex="-1"/'
expect 1 'with nothing chosen Tab lands on rg-rest-l-1, not the first option'

reset_copy
edit design/system.html 's/id="rg-chosen-l-1" tabindex="0"/id="rg-chosen-l-1" tabindex="-1"/; s/id="rg-chosen-l-0" tabindex="-1"/id="rg-chosen-l-0" tabindex="0"/'
expect 1 'Tab lands on rg-chosen-l-0 while rg-chosen-l-1 is chosen'

reset_copy
edit design/system.html 's/id="rg-rest-l-0" tabindex="0"/id="rg-rest-l-0" tabindex="-1"/'
expect 1 '0 radios answer Tab, wanted exactly 1'

reset_copy
edit design/system.html 's/id="rg-disabled-l-2" tabindex="-1" class="radio-control" disabled>/id="rg-disabled-l-2" tabindex="-1" class="radio-control">/'
expect 1 'artboard: the light matrix does not show the disabled state'

reset_copy
edit design/system.html 's/id="rg-focused-l-1" tabindex="0" class="radio-control is-focused"/id="rg-focused-l-1" tabindex="0" class="radio-control"/'
expect 1 'artboard: the light matrix does not show the focused state'

# 7. The section CSS keeps the measurements it claims.
reset_copy
edit design/system.html 's/\.radio-group{display:flex; flex-direction:column; gap:\.5rem}/.radio-group{display:block; flex-direction:column; gap:.5rem}/'
expect 1 'artboard: .radio-group is not a flex column'

reset_copy
edit design/system.html 's/\.radio-row{display:flex; align-items:center; gap:\.5rem}/.radio-row{display:flex; align-items:center; gap:.25rem}/'
expect 1 'artboard .radio-row: gap 4 px, under the 8 px minimum'

reset_copy
edit design/system.html 's/min-inline-size:2.75rem; min-block-size:2.75rem/min-inline-size:2.25rem; min-block-size:2.75rem/'
expect 1 'artboard .radio-control: hit target 36 px, under the 44 px minimum'

reset_copy
edit design/system.html 's/outline:3px solid var(--ring); outline-offset:2px}/outline:2px solid var(--ring); outline-offset:2px}/'
expect 1 'artboard .radio-control:focus-visible: does not draw the 3 px --ring ring'

reset_copy
edit design/system.html 's/border:1px solid var(--input); border-radius:50%; background:var(--background)}/border:1px solid var(--input); border-radius:var(--radius-sm); background:var(--background)}/'
expect 1 'artboard .radio-mark: does not declare border-radius:50%'

reset_copy
edit design/system.html 's/\.radio-dot{display:none;/.radio-dot{display:block;/'
expect 1 'artboard .radio-dot: does not declare display:none'

# 8. The shipped files pass.
reset_copy
expect_ok

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
