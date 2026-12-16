#!/usr/bin/env sh
# The alert contract is only worth what its failures are worth. Every case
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
  cp scripts/check_alert.py scripts/artboard_css.py scripts/verify_tokens.py "$work/scripts/"
  cp registry/ui/alert.tsx "$work/registry/ui/"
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
  if out=$(cd "$work" && python3 scripts/check_alert.py 2>&1); then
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
  if out=$(cd "$work" && python3 scripts/check_alert.py 2>&1); then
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

# The shipped files are green to begin with.
reset_copy
expect_ok

# 1. Exactly four variants, each with its own token pair.
reset_copy
edit registry/ui/alert.tsx 's/^  warning: /  warningX: /'
expect 1 'variants are'

reset_copy
edit registry/ui/alert.tsx 's/bg-\[var(--info-surface)\]/bg-[var(--info)]/'
expect 1 'no bg-[var(--info-surface)]'

reset_copy
edit registry/ui/alert.tsx 's/text-\[var(--success-surface-foreground)\]/text-[var(--success)]/'
expect 1 'no text-[var(--success-surface-foreground)]'

reset_copy
edit registry/ui/alert.tsx 's/bg-\[var(--warning)\]/bg-[var(--warning-foreground)]/'
expect 1 'no bg-[var(--warning)]'

reset_copy
edit registry/ui/alert.tsx 's/border-destructive/border-border/'
expect 1 'no border-destructive'

reset_copy
edit registry/ui/alert.tsx 's/bg-background/bg-card/'
expect 1 'no bg-background'

reset_copy
edit registry/ui/alert.tsx 's/text-destructive"/text-foreground"/'
expect 1 'no text-destructive'

# 2. Never the raw Bootstrap green, never opacity, never a dismiss control.
reset_copy
edit registry/ui/alert.tsx 's/bg-\[var(--success-surface)\]/bg-[#5cb85c]/'
expect 1 '#5cb85c'

reset_copy
edit registry/ui/alert.tsx 's/"flex w-full/"opacity-70 flex w-full/'
expect 1 'component: opacity'

reset_copy
edit registry/ui/alert.tsx 's/role={role}/onClick={() => {}} role={role}/'
expect 1 'component: onClick'

# 3. The role is derived from the variant, never hardcoded.
reset_copy
edit registry/ui/alert.tsx 's/? "alert" : "status"/? "status" : "status"/'
expect 1 'does not derive role from the variant'

reset_copy
edit registry/ui/alert.tsx 's/role={role}/role="status"/'
expect 1 'hardcodes a role literal'

# 4. Title, description and the named icon.
reset_copy
edit registry/ui/alert.tsx 's/data-slot="alert-description"/data-slot="alert-note"/'
expect 1 'no alert-description slot'

reset_copy
edit registry/ui/alert.tsx 's/  title: string$/  title?: string/'
expect 1 'does not require a title with an optional description'

reset_copy
edit registry/ui/alert.tsx 's/role="img"/role="presentation"/'
expect 1 'the icon carries no accessible name'

reset_copy
edit registry/ui/alert.tsx 's/iconLabel: string/iconLabel?: string/'
expect 1 'does not tie an icon to an iconLabel'

# 5. The artboard section.
reset_copy
edit design/system.html 's/id="alert"/id="notice"/'
expect 1 'no <section class="component-section" id="alert">'

reset_copy
edit design/system.html 's/class="alert alert-destructive" role="alert"/class="alert alert-destructive" role="status"/g'
expect 1 'destructive is role="status", wanted "alert"'

reset_copy
edit design/system.html 's|<h2>Alert</h2>|<h2>Alert</h2><button type="button">Cerrar</button>|'
expect 1 'renders a button'

reset_copy
edit design/system.html 's|<h2>Alert</h2>|<h2>Alert</h2><span>sonner</span>|'
expect 1 'artboard: sonner'

reset_copy
edit design/system.html 's/class="alert-description"/class="alert-note"/g'
expect 1 'description(s) for 4 alerts'

reset_copy
edit design/system.html 's/aria-label="Información"/aria-label=""/g'
expect 1 'named icon(s) for 4 alerts'

reset_copy
edit design/system.html 's/aria-hidden="true"/aria-hidden="false"/g'
expect 1 'the glyphs are not hidden'

# 6. The section CSS states each variant from its own tokens.
reset_copy
edit design/system.html 's/display:flex; align-items:flex-start; gap:.75rem/display:block; align-items:flex-start; gap:.75rem/'
expect 1 'is not a bordered flex surface'

reset_copy
edit design/system.html 's/border-radius:var(--radius-md)/border-radius:var(--radius)/'
expect 1 'does not take --radius-md'

reset_copy
edit design/system.html 's/border-color:var(--info-surface); background:var(--info-surface)/border-color:var(--info-surface); background:var(--background)/'
expect 1 'does not declare background:var(--info-surface)'

reset_copy
edit design/system.html 's/border-color:var(--success-surface)/border-color:var(--success)/'
expect 1 'does not declare border-color:var(--success-surface)'

reset_copy
edit design/system.html 's/color:var(--warning-foreground)/color:var(--warning)/'
expect 1 'does not declare color:var(--warning-foreground)'

reset_copy
edit design/system.html 's/border-color:var(--destructive); background:var(--background)/border-color:var(--border); background:var(--background)/'
expect 1 'does not declare border-color:var(--destructive)'

# 7. verify_tokens.py measures the four pairs per theme.
reset_copy
edit scripts/verify_tokens.py 's/("warning-foreground on warning", "warning-foreground", "warning", 4.5)/("warning-foreground on warning", "warning-foreground", "warning", 3.0)/'
expect 1 'verify_tokens.py lacks ("warning-foreground on warning"'

reset_copy
edit scripts/verify_tokens.py 's/("dark alert destructive text on background"/("dark destructive alert text on background"/'
expect 1 'the dark destructive text pair is measured'

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
