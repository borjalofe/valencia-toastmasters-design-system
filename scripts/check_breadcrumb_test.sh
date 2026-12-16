#!/usr/bin/env sh
# Contract test for scripts/check_breadcrumb.py. Every case runs on a copy in a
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
  (cd "$work/repo" && python3 scripts/check_breadcrumb.py) 2>&1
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
    report 0 "the shipped breadcrumb contract passes"
  else
    report 1 "the shipped breadcrumb contract passes (status $status)"
    printf '%s\n' "$out" | tail -n 5 | sed 's/^/      /'
  fi
}

reset_copy
expect_ok

reset_copy; edit registry/ui/breadcrumb.tsx '/aria-label="Breadcrumb"/d'
expect 1 "the nav carries no default aria-label"

reset_copy; edit registry/ui/breadcrumb.tsx 's/<ol/<ul/'
expect 1 "the list is not an ol"

reset_copy; edit registry/ui/breadcrumb.tsx '/^  BreadcrumbEllipsis,$/d'
expect 1 "exports are incomplete: BreadcrumbEllipsis"

reset_copy; edit registry/ui/breadcrumb.tsx 's/aria-current="page"/aria-current="step"/'
expect 1 'the page item does not carry aria-current="page"'

reset_copy; edit registry/ui/breadcrumb.tsx 's|      aria-current="page"|      href="#"\n      aria-current="page"|'
expect 1 "the page item carries an href"

reset_copy; edit registry/ui/breadcrumb.tsx 's/visited:text-\[var(--link-visited)\] //'
expect 1 "link classes are missing --link-visited"

reset_copy; edit registry/ui/breadcrumb.tsx 's/hover:text-\[var(--link-hover)\] focus-visible:text-\[var(--link-hover)\]//'
expect 1 "link classes lack a hover variant"

reset_copy; edit registry/ui/breadcrumb.tsx 's/visited:text-\[var(--link-visited)\]/text-[var(--link-visited)]/'
expect 1 "link classes lack a visited variant"

reset_copy; edit registry/ui/breadcrumb.tsx 's/ChevronRight/ChevronLeft/g'
expect 1 "the separator does not render ChevronRight"

reset_copy; edit registry/ui/breadcrumb.tsx '/from "lucide-react"/d'
expect 1 "the component does not import ChevronRight from lucide-react"

reset_copy; edit registry/ui/breadcrumb.tsx '0,/^      aria-hidden="true"$/s///'
expect 1 'the separator item does not carry aria-hidden="true"'

reset_copy; edit registry/ui/breadcrumb.tsx 's/role="presentation"/role="note"/'
expect 1 "the separator item is not role=presentation"

reset_copy; edit registry/ui/breadcrumb.tsx 's|      role="presentation"|      aria-label="Separador"\n      role="presentation"|'
expect 1 "the separator carries an aria-label and would be announced"

reset_copy; edit design/system.html 's/id="breadcrumb"/id="migas"/'
expect 1 "section #breadcrumb is missing"

reset_copy; edit design/system.html 's/>Dos niveles</>Doble</g'
expect 1 "light: variant names are incomplete"

reset_copy; edit design/system.html 's/class="breadcrumb-mobile"/class="breadcrumb-wide"/g'
expect 1 "light: the collapsed trail has no mobile frame"

reset_copy; edit design/system.html '0,/class="breadcrumb-page" aria-current="page"/s//class="breadcrumb-page"/'
expect 1 "light: trail 1 does not end in a span with aria-current=page"

reset_copy; edit design/system.html '0,/class="breadcrumb-link"/s//class="breadcrumb-link" aria-current="page"/'
expect 1 "light: trail 1 announces 2"

reset_copy; edit design/system.html '0,/class="breadcrumb-separator" role="presentation" aria-hidden="true"/s//class="breadcrumb-separator" role="presentation"/'
expect 1 "light: trail 1 has a separator that is not aria-hidden"

reset_copy; edit design/system.html 's/breadcrumb-link is-visited/breadcrumb-link/g'
expect 1 "light: no visited link sample"

reset_copy; edit design/system.html 's/breadcrumb-link is-hover/breadcrumb-link/g'
expect 1 "light: no hover link sample"

reset_copy; edit design/system.html 's/class="breadcrumb-link"/class="breadcrumb-link is-visited"/g'
expect 1 "light: no unvisited link sample"

reset_copy; edit design/system.html 's/\.breadcrumb-link{color:var(--link);/.breadcrumb-link{color:var(--link-hover);/'
expect 1 "the link does not paint --link"

reset_copy; edit design/system.html 's/\.breadcrumb-link:visited{color:var(--link-visited)}/.breadcrumb-link:visited{color:var(--link)}/'
expect 1 "the visited link does not paint --link-visited"

reset_copy; edit design/system.html 's/\.breadcrumb-link:hover, \.breadcrumb-link:focus-visible{color:var(--link-hover)/.breadcrumb-link:hover, .breadcrumb-link:focus-visible{color:var(--link)/'
expect 1 "the hovered link does not paint --link-hover"

reset_copy; edit design/system.html 's/\.breadcrumb-link:visited{color:var(--link-visited)}/.breadcrumb-link:visited-x{color:var(--link-visited)}/'
expect 1 "the hover rule does not come after the visited rule"

reset_copy; edit design/system.html 's/\.breadcrumb-link\.is-visited{color:var(--link-visited)}/.breadcrumb-link.is-visited{color:var(--link)}/'
expect 1 "the visible visited sample does not paint --link-visited"

reset_copy; edit design/system.html 's/\.breadcrumb-link\.is-hover{color:var(--link-hover); text-decoration:underline}/.breadcrumb-link.is-hover{color:var(--link); text-decoration:underline}/'
expect 1 "the visible hover sample does not paint --link-hover"

reset_copy; edit scripts/verify_tokens.py '/("link-visited on background", "link-visited", "background", 4.5),/d'
expect 1 'verify_tokens does not measure ("link-visited on background"'

reset_copy; edit preset/tokens.css 's/6.16:1 on white/6.15:1 on white/'
expect 1 "the token sheet no longer records --link-visited at 6.16:1 on white"

reset_copy; edit design/system.md 's/- Breadcrumb:/- Migas:/'
expect 1 "the sheet has no breadcrumb rule"

reset_copy; edit design/system.md 's/aria-current="page"/aria-current/g'
expect 1 "the breadcrumb rule does not state aria-current=page"

reset_copy; edit design/system.md 's/generalisation/generalization/'
expect 1 "the sheet lacks the generalisation note for --link-visited"

reset_copy; edit package.json '/"lucide-react"/d'
expect 1 "package.json does not declare lucide-react"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
