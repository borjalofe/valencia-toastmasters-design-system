#!/usr/bin/env sh
# The switch contract is only worth what its failures are worth. Every case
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
  cp scripts/check_switch.py scripts/field_contract.py scripts/control_height.py \
     scripts/artboard_css.py scripts/verify_tokens.py "$work/scripts/"
  cp registry/ui/switch.tsx "$work/registry/ui/"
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
  if out=$(cd "$work" && python3 scripts/check_switch.py 2>&1); then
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
  if out=$(cd "$work" && python3 scripts/check_switch.py 2>&1); then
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

# 1. The touch target is a floor, never a fixed height, and the track is not it.
reset_copy
edit registry/ui/switch.tsx 's/"group inline-flex min-h-11 /"group inline-flex min-h-9 /'
expect 1 'floor 36 px, under the 44 px minimum'

reset_copy
edit registry/ui/switch.tsx 's/"group inline-flex min-h-11 /"group h-11 inline-flex min-h-11 /'
expect 1 'fixes 44 px of height, so the touch target is not a floor'

reset_copy
edit registry/ui/switch.tsx 's/"group inline-flex min-h-11 /"group inline-flex /'
expect 1 'component root: declares no floor, so 44 px is unproven'

reset_copy
edit registry/ui/switch.tsx 's/"flex h-6 w-10/"flex min-h-11 h-6 w-10/'
expect 1 'component track: declares a floor, so the track became the touch target'

# 2. The track names its box, its shape and its tokens.
reset_copy
edit registry/ui/switch.tsx 's/"flex h-6 w-10 items-center rounded-full p-1"/"flex h-6 w-10 items-center p-1"/'
expect 1 'component track: no rounded-full'

reset_copy
edit registry/ui/switch.tsx 's/bg-\[var(--brand-surface-500)\]/bg-secondary/'
expect 1 'component track: no bg-[var(--brand-surface-500)]'

reset_copy
edit registry/ui/switch.tsx 's/checked\]:bg-primary"/checked]:bg-foreground"/'
expect 1 'component track: no group-data-[state=checked]:bg-primary'

reset_copy
edit registry/ui/switch.tsx 's/group-data-\[disabled\]:bg-muted"/group-data-[disabled]:bg-background"/'
expect 1 'component track: no group-data-[disabled]:bg-muted'

# 3. The thumb travels and changes fill, and keeps both fills named.
reset_copy
edit registry/ui/switch.tsx 's/"size-4 rounded-full/"size-5 rounded-full/'
expect 1 'component thumb: no size-4'

reset_copy
edit registry/ui/switch.tsx 's/bg-\[var(--brand-ink-900)\]/bg-background/'
expect 1 'component thumb: no bg-[var(--brand-ink-900)]'

reset_copy
edit registry/ui/switch.tsx 's/group-data-\[state=checked\]:translate-x-4 //'
expect 1 'component thumb: no group-data-[state=checked]:translate-x-4'

reset_copy
edit registry/ui/switch.tsx 's/group-data-\[state=checked\]:bg-primary-foreground"/group-data-[state=checked]:bg-background"/'
expect 1 'component thumb: no group-data-[state=checked]:bg-primary-foreground'

reset_copy
edit registry/ui/switch.tsx 's/group-data-\[disabled\]:bg-muted-foreground/group-data-[disabled]:bg-muted/'
expect 1 'component thumb: no group-data-[disabled]:bg-muted-foreground'

# 4. Radix keeps the state and the keys; the type keeps the name.
reset_copy
edit registry/ui/switch.tsx 's/data-slot="switch"/aria-checked data-slot="switch"/'
expect 1 'component: declares aria-checked, a second source of truth next to Radix'

reset_copy
edit registry/ui/switch.tsx 's/{\.\.\.props}/{...props} onKeyDown={undefined}/'
expect 1 'component: declares its own key handler, which competes with Radix'

reset_copy
edit registry/ui/switch.tsx 's/"aria-labelledby": string/"aria-labelledby"?: string/'
expect 1 'component: the switch type does not require a name'

reset_copy
edit registry/ui/switch.tsx 's/import \* as SwitchPrimitive/import * as Checkbox\nimport * as SwitchPrimitive/'
expect 1 'component: reaches for a checkbox, which is a form control, not a switch'

reset_copy
edit registry/ui/switch.tsx 's/data-slot="switch"/cardClasses data-slot="switch"/'
expect 1 'component: renders a card, which is a selectable surface and not a switch'

# 5. Focus is one ring, disabled is never opacity, and no token is borrowed.
reset_copy
edit registry/ui/switch.tsx 's/ focus-visible:outline-ring//'
expect 1 'component root: no focus-visible:outline-ring'

reset_copy
edit registry/ui/switch.tsx 's/"group inline-flex min-h-11 /"group outline-none inline-flex min-h-11 /'
expect 1 'component: outline-none — the outline must never be switched off'

reset_copy
edit registry/ui/switch.tsx 's/"group inline-flex min-h-11 /"group opacity-50 inline-flex min-h-11 /'
expect 1 'component: opacity-50 — disabled is the muted pair, never transparency'

reset_copy
edit registry/ui/switch.tsx 's/bg-\[var(--brand-surface-500)\]/border-border bg-[var(--brand-surface-500)]/'
expect 1 'component: border-border — the border must not come from --border, which fails 3:1'

reset_copy
edit registry/ui/switch.tsx 's#@radix-ui/react-switch#@radix-ui/react-slot#'
expect 1 'component: no @radix-ui/react-switch import'

reset_copy
edit registry/ui/switch.tsx 's/<SwitchPrimitive.Thumb/<span/'
expect 1 'component: does not render SwitchPrimitive.Thumb'

reset_copy
edit registry/ui/switch.tsx 's/ aria-hidden="true"//'
expect 1 'component: the track is not a separate, hidden element inside the named root'

# 6. The artboard names every switch and shows the four states in both themes.
reset_copy
edit design/system.html 's/id="switch"/id="toogle"/'
expect 1 'artboard: no <section class="component-section" id="switch">'

reset_copy
edit design/system.html 's/ aria-labelledby="sw-on-l-name"//'
expect 1 'artboard light switch 1: no aria-labelledby, so the switch has no name'

reset_copy
edit design/system.html 's/for="sw-off-l"/for="sw-nowhere"/'
expect 1 'artboard light switch 2: the label does not point at sw-off-l'

reset_copy
edit design/system.html 's/role="switch" aria-checked="false" id="sw-off-l"/role="checkbox" aria-checked="false" id="sw-off-l"/'
expect 1 'artboard: the light matrix renders 3 switches, wanted 4'

reset_copy
edit design/system.html 's/aria-checked="true"/aria-checked="false"/g'
expect 1 'artboard: the light matrix does not show the on state'

# 7. The section CSS states the boxes, the travel and the fills.
reset_copy
edit design/system.html 's/background:var(--brand-surface-500)}/background:var(--secondary)}/'
expect 1 'artboard .switch-track: does not declare background:var(--brand-surface-500)'

reset_copy
edit design/system.html 's/transform:translateX(1rem); //'
expect 1 'artboard .switch-control[aria-checked="true"] .switch-thumb: does not declare transform:translateX(1rem)'

reset_copy
edit design/system.html 's/outline:3px solid var(--ring); outline-offset:2px}/outline:none}/'
expect 1 'artboard .switch-control:focus-visible: does not draw the 3 px --ring ring'

# 8. Thumb contrast is declared to the token verifier in both themes.
reset_copy
edit scripts/verify_tokens.py 's/"switch thumb on off track", "brand-ink-900", "brand-surface-500", 3.0/"switch thumb on off track", "foreground", "brand-surface-500", 3.0/'
expect 1 'tokens: verify_tokens.py lacks ("switch thumb on off track", "brand-ink-900", "brand-surface-500", 3.0)'

# 9. The shipped files pass.
reset_copy
expect_ok

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" -eq 0 ]
