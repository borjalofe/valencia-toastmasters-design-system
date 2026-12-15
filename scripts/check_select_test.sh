#!/usr/bin/env sh
# The select contract is only worth what its failures are worth. Every case below
# breaks one rule on a copy of the shipped files and expects the check to say so:
# a check that stays green after a defect documents nothing. The working tree is
# never touched.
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
  cp scripts/check_select.py scripts/field_contract.py scripts/control_height.py \
     scripts/artboard_css.py "$work/scripts/"
  cp registry/ui/select.tsx "$work/registry/ui/"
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
  if out=$(cd "$work" && python3 scripts/check_select.py 2>&1); then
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

# expect_ok: the shipped files pass every check. The count in the summary is
# free, so adding a check does not break the baseline, but the summary must keep
# its shape and no check may have failed.
expect_ok() {
  if out=$(cd "$work" && python3 scripts/check_select.py 2>&1); then
    status=0
  else
    status=$?
  fi
  if [ "$status" = 0 ] &&
     printf '%s\n' "$out" | grep -qE '^RESULT: all [0-9]+ checks passed$' &&
     ! printf '%s\n' "$out" | grep -q 'FAIL'; then
    pass=$((pass + 1))
    printf 'PASS  %s\n' "the shipped files pass and the summary names the count"
  else
    fail=$((fail + 1))
    printf 'FAIL  %s (status %s, wanted 0)\n' "the shipped files pass and the summary names the count" "$status"
    printf '%s\n' "$out" | tail -8 | sed 's/^/      /'
  fi
}

reset_copy
expect_ok

# 1. The trigger is a field: floor, boundary, ring, invalid border, disabled pair.
reset_copy
edit registry/ui/select.tsx 's/min-h-11 /min-h-9 /'
expect 1 "floor 36 px, under the 44 px minimum"

reset_copy
edit registry/ui/select.tsx 's/"border-input bg-background/"border-border bg-background/'
expect 1 "the border must not come from --border, which fails 3:1"

reset_copy
edit registry/ui/select.tsx 's/ focus-visible:outline-ring//'
expect 1 "no focus-visible:outline-ring"

reset_copy
edit registry/ui/select.tsx 's/"flex min-h-11/"flex outline-none min-h-11/'
expect 1 "the outline must never be switched off"

reset_copy
edit registry/ui/select.tsx 's/"aria-invalid:border-destructive",//'
expect 1 "no aria-invalid:border-destructive"

reset_copy
edit registry/ui/select.tsx 's/ disabled:bg-muted//'
expect 1 "no disabled:bg-muted"

# 2. Opening the list must not resize the trigger.
reset_copy
edit registry/ui/select.tsx 's/"flex min-h-11 w-full min-w-0/"flex min-h-11 min-w-0/'
expect 1 "no w-full"

reset_copy
edit registry/ui/select.tsx 's/"focus-visible:outline-3/"data-[state=open]:w-40 focus-visible:outline-3/'
expect 1 "the trigger resizes when the list opens"

reset_copy
edit registry/ui/select.tsx 's/"focus-visible:outline-3/"data-[state=open]:h-12 focus-visible:outline-3/'
expect 1 "the trigger resizes when the list opens"

reset_copy
edit registry/ui/select.tsx 's/"focus-visible:outline-3/"data-[state=open]:size-10 focus-visible:outline-3/'
expect 1 "the trigger resizes when the list opens"

reset_copy
edit registry/ui/select.tsx 's/.*border-ring.*//'
expect 1 "no data-[state=open]:border-ring"

# 3. The popup is --popover with the decorative edge, never the field boundary.
reset_copy
edit registry/ui/select.tsx 's/bg-popover p-1/bg-background p-1/'
expect 1 "the popup surface is not --popover"

reset_copy
edit registry/ui/select.tsx 's/border border-border/border border-input/'
expect 1 "the panel edge borrowed the field boundary token"

reset_copy
edit registry/ui/select.tsx 's/max-h-\[var(--radix-select-content-available-height)\]/max-h-72/'
expect 1 "the popup height ignores the space the viewport leaves"

reset_copy
edit registry/ui/select.tsx 's/ min-w-32/ max-h-72 min-w-32/'
expect 1 "a fixed maximum ignores the space left by the trigger"

reset_copy
edit registry/ui/select.tsx 's/ overflow-y-auto//'
expect 1 "a list taller than the panel would be clipped"

reset_copy
edit registry/ui/select.tsx 's/my-1 h-px bg-border/my-1 h-px/'
expect 1 "SelectSeparator does not declare bg-border"

reset_copy
edit registry/ui/select.tsx 's/my-1 h-px bg-border/my-1 h-px/; s/rounded-md border px-3 py-2 text-left/rounded-md border px-3 py-2 text-left bg-border/'
expect 1 "SelectSeparator does not declare bg-border"

reset_copy
edit registry/ui/select.tsx 's/text-sm font-semibold text-muted-foreground/text-sm font-semibold/'
expect 1 "SelectLabel does not declare text-muted-foreground"

# 4. The highlighted item is the accent pair; the disabled item is a token.
reset_copy
edit registry/ui/select.tsx 's/focus:bg-accent focus:text-accent-foreground/focus:bg-muted focus:text-accent-foreground/'
expect 1 "no focus:bg-accent"

reset_copy
edit registry/ui/select.tsx 's/focus:text-accent-foreground/focus:text-foreground/'
expect 1 "no focus:text-accent-foreground"

reset_copy
edit registry/ui/select.tsx 's/data-\[disabled\]:text-muted-foreground/data-[disabled]:text-foreground/'
expect 1 "no data-[disabled]:text-muted-foreground"

reset_copy
edit registry/ui/select.tsx 's/"data-\[disabled\]:pointer-events-none/"data-[disabled]:pointer-events-none data-[disabled]:opacity-50/'
expect 1 "opacity makes the item's contrast unmeasurable"

# 5. One keyboard model: the primitive's, not a second one written here.
reset_copy
edit registry/ui/select.tsx 's|      data-slot="select-trigger"|      data-slot="select-trigger" onKeyDown={(event) => event.stopPropagation()}|'
expect 1 "a second keyboard model beside the primitive"

reset_copy
edit registry/ui/select.tsx 's|      data-slot="select-trigger"|      data-slot="select-trigger" aria-expanded={true}|'
expect 1 "sets aria-expanded itself"

reset_copy
edit registry/ui/select.tsx 's|      data-slot="select-content"|      data-slot="select-content" role="listbox"|'
expect 1 "writes an ARIA role the primitive already provides"

reset_copy
edit registry/ui/select.tsx 's|        <SelectPrimitive.Viewport>{children}</SelectPrimitive.Viewport>|<input type="search" aria-label="Buscar" /><SelectPrimitive.Viewport>{children}</SelectPrimitive.Viewport>|'
expect 1 "adds a search input, which this scope excludes"

reset_copy
edit registry/ui/select.tsx 's|        <SelectPrimitive.Viewport>{children}</SelectPrimitive.Viewport>|<select><option>Valencia</option></select><SelectPrimitive.Viewport>{children}</SelectPrimitive.Viewport>|'
expect 1 "renders a native select, which is v0.2 scope"

reset_copy
edit registry/ui/select.tsx 's/import \* as SelectPrimitive from "@radix-ui\/react-select"/import * as SelectPrimitive from ".\/nowhere"/'
expect 1 "does not import @radix-ui/react-select"

reset_copy
edit package.json 's|"@radix-ui/react-select": "\^2.4.4",||'
expect 1 "does not declare @radix-ui/react-select"

# 6. The artboard mirrors the component, in both themes.
reset_copy
edit design/system.html 's|<span class="variant-name">con grupo</span>|<span class="variant-name">grupo simple</span>|'
expect 1 "no sample named con grupo in light"

reset_copy
edit design/system.html 's|.select-trigger\[data-state="open"\]{border-color:var(--ring)}|.select-trigger[data-state="open"]{border-color:var(--ring); width:100%}|'
expect 1 "declares a size, so opening moves the form"

reset_copy
edit design/system.html 's|color:var(--foreground); background:var(--background); border:1px solid var(--input)|color:var(--foreground); background:var(--background); border:1px solid var(--border)|'
expect 1 "the boundary is not 1px solid --input"

reset_copy
edit design/system.html 's|.select-item.is-active{background:var(--accent)|.select-item.is-active{background:var(--muted)|'
expect 1 "does not use --accent with --accent-foreground"

reset_copy
edit design/system.html 's|.select-item\[aria-disabled="true"\]{color:var(--muted-foreground)}|.select-item[aria-disabled="true"]{color:var(--muted-foreground); opacity:.5}|'
expect 1 "dims with opacity, so contrast is unmeasurable"

reset_copy
edit design/system.html 's|border:1px solid var(--border); border-radius:var(--radius-md); background:var(--popover)|border:1px solid var(--input); border-radius:var(--radius-md); background:var(--popover)|'
expect 1 "does not declare that the panel edge is the decorative --border"

printf '\n%d case(s), %d failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
