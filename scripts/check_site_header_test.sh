#!/usr/bin/env sh
# Contract test for scripts/check_site_header.py. Every case runs on a copy in a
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
  (cd "$work/repo" && python3 scripts/check_site_header.py) 2>&1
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
    report 0 "the shipped site header contract passes"
  else
    report 1 "the shipped site header contract passes (status $status)"
    printf '%s\n' "$out" | tail -n 5 | sed 's/^/      /'
  fi
}

reset_copy
expect_ok

C=registry/blocks/site-header/site-header.tsx

reset_copy; edit "$C" 's/^export { SiteHeader, SiteSearch, NavSubmenu, headerItemClasses, ringClasses }$/export { SiteSearch, NavSubmenu, headerItemClasses, ringClasses }/'
expect 1 "the block does not export SiteHeader"

reset_copy; edit "$C" 's/"\[--site-header-height:9rem\] sticky top-0 z-\[var(--z-sticky)\] w-full"/"w-full"/'
expect 1 "the header is not sticky"

reset_copy; edit "$C" 's/sticky top-0 z-\[var(--z-sticky)\] w-full/sticky top-0 z-10 w-full/'
expect 1 "the header does not use --z-sticky"

reset_copy; edit "$C" 's/bg-\[var(--brand-maroon-600)\]/bg-[var(--brand-maroon-700)]/'
expect 1 "the top bar is not --brand-maroon-600 at 42px"

reset_copy; edit "$C" 's/linear-gradient(180deg,var(--brand-maroon-400),var(--brand-maroon-700))/linear-gradient(180deg,var(--brand-maroon-400),var(--brand-maroon-600))/'
expect 1 "the band does not paint the brand gradient from #892c3b to #69212d"

reset_copy; edit "$C" 's/max-w-\[var(--container-nav)\]/max-w-6xl/g'
expect 1 "the content is not inside --container-nav"

reset_copy; edit "$C" 's/\[--site-header-height:9rem\]/[--site-header-height:8rem]/'
expect 1 "the header does not declare --site-header-height at 9rem"

reset_copy; edit "$C" 's/scroll-mt-\[var(--site-header-height)\]/scroll-mt-0/g'
expect 1 "the header focusables have no scroll-margin from --site-header-height"

reset_copy; edit design/system.html 's/html{scroll-padding-top:9rem}/html{scroll-padding-top:0}/'
expect 1 "the artboard does not pad scrolling with the header height"

reset_copy; edit "$C" 's/ring-\[var(--brand-surface-0)\]/ring-[var(--ring)]/g'
expect 1 "the header uses --ring on the brand gradient"

reset_copy; edit "$C" 's/^        onClick={() => setOpen((value) => !value)}$/        onClick={() => setOpen((value) => !value)}\n        onMouseEnter={() => setOpen(true)}/'
expect 1 "the block opens on onMouseEnter"

reset_copy; edit "$C" 's/hover:bg-\[color-mix(in_srgb,var(--brand-surface-0)_14%,transparent)\]/group-hover:block/g'
expect 1 "the block opens on group-hover:"

reset_copy; edit "$C" 's/hidden={!open}/hidden={open}/'
expect 1 "the submenu panel is not driven by the hidden attribute"

reset_copy; edit "$C" 's/aria-expanded={open}/aria-expanded="true"/'
expect 1 "the submenu trigger does not announce aria-expanded"

reset_copy; edit "$C" 's/"ArrowDown"/"Down"/g'
expect 1 "the submenu does not handle ArrowDown"

reset_copy; edit "$C" 's/aria-expanded={mobileOpen}/aria-expanded="true"/'
expect 1 "the mobile toggle does not announce aria-expanded"

reset_copy; edit "$C" 's/    if (event.key !== "Tab") return/    if (event.key !== "Enter") return/'
expect 1 "the mobile panel does not handle Tab"

reset_copy; edit "$C" 's/event\.shiftKey/false/g'
expect 1 "the mobile panel does not wrap with Shift+Tab"

reset_copy; edit "$C" 's/        if (event.key === "Escape" \&\& mobileOpen) {/        if (event.key === "Esc" \&\& mobileOpen) {/'
expect 1 "Escape does not close the mobile disclosure"

reset_copy; edit "$C" 's/    if (returnFocus) openerRef.current?.focus()/    if (returnFocus) void openerRef/' 
expect 1 "the mobile disclosure does not return focus to its opener"

reset_copy; edit "$C" '3a import { Sheet } from "@/registry/ui/sheet"'
expect 1 "the block uses Sheet, which arrives in a later version"

reset_copy; edit "$C" 's/<Input$/<input/'
expect 1 "the search does not use the Input component"

reset_copy; edit "$C" 's/      role="search"/      role="none"/'
expect 1 "the search is not a search landmark visible from md"

reset_copy; edit "$C" 's/<Label htmlFor={id} className="sr-only">/<label className="sr-only">/'
expect 1 "the search input has no label"

reset_copy; edit design/system.html 's/<span class="variant-name">Móvil abierto<\/span>/<span class="variant-name">Móvil<\/span>/'
expect 1 "light: the Móvil abierto variant is missing"

reset_copy; edit design/system.html 's/class="matrix" data-theme="dark"/class="matrix" data-theme="dim"/'
expect 1 "the section has no dark matrix"

reset_copy; edit design/system.html 's/data-layout="desktop" data-state="desktop"/data-layout="mobile" data-state="desktop"/'
expect 1 "the desktop layout is missing"

reset_copy; edit design/system.html 's/aria-label="Cerrar menú"/aria-label="Cerrar"/g'
expect 1 "the open disclosure has no close label"

reset_copy; edit design/system.html 's/      <li><code>--z-sticky<\/code><\/li>//'
expect 1 "the section does not list --z-sticky"

reset_copy; edit design/system.html 's/  \.site-header-link:hover{background:var(--accent); color:var(--accent-foreground)}/  .site-header-submenu:hover{display:block}/'
expect 1 "a hover rule reveals the submenu or the mobile panel"

reset_copy; edit design/system.html 's/toggle\.focus()/void 0/g'
expect 1 "the artboard demo does not return focus on Escape"

reset_copy; edit design/system.md 's/^- SiteHeader:/- Header:/'
expect 1 "the sheet has no SiteHeader rule"

reset_copy; edit design/system.md 's/Navigation opens on click, `Enter`, `Space` and the arrow keys, never on hover/Navigation opens on focus/'
expect 1 "the sheet does not state the click-only navigation"

reset_copy; edit design/system.md 's/`aria-expanded`, keeps focus inside/keeps focus inside/'
expect 1 "the sheet does not state the disclosure contract"

reset_copy; rm -f "$work/repo/docs/blocks/site-header.md"
expect 1 "docs/blocks/site-header.md is missing"

reset_copy; edit docs/blocks/site-header.md 's/--z-sticky/--layers/g'
expect 1 "the block doc does not name --z-sticky"

reset_copy; edit docs/blocks/site-header.md 's/click/foco/g; s/hover/puntero/g'
expect 1 "the block doc does not give the click-only reason"

reset_copy; edit docs/blocks/site-header.md 's/--site-header-height/--header-height/g'
expect 1 "the block doc does not document the sticky focus offset"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
