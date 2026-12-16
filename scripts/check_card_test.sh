#!/usr/bin/env sh
# The card contract is only worth what its failures are worth. Every case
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
  cp scripts/check_card.py scripts/artboard_css.py scripts/verify_tokens.py "$work/scripts/"
  cp registry/ui/card.tsx "$work/registry/ui/"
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
  if out=$(cd "$work" && python3 scripts/check_card.py 2>&1); then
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
  if out=$(cd "$work" && python3 scripts/check_card.py 2>&1); then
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

# 1. The six parts and the two variants.
reset_copy
edit registry/ui/card.tsx 's/^  navy: /  navyX: /'
expect 1 'variants are'

reset_copy
edit registry/ui/card.tsx 's/data-slot="card-content"/data-slot="card-body"/'
expect 1 'no card-content slot'

reset_copy
edit registry/ui/card.tsx 's/^function CardFooter(/function CardFoot(/'
expect 1 'no CardFooter component'

reset_copy
edit registry/ui/card.tsx 's/data-variant={variant}/data-variant="default"/'
expect 1 'does not write data-variant from the variant prop'

# 2. Rest without shadow, hover with shadow and a 2 px rise, nothing else.
reset_copy
edit registry/ui/card.tsx 's/duration-\[var(--duration-base)\]/duration-\[var(--duration-slow)\]/'
expect 1 'component: no duration-[var(--duration-base)]'

reset_copy
edit registry/ui/card.tsx 's/"group flex w-full/"group flex w-full shadow-md/'
expect 1 'declares a shadow outside the hover state'

reset_copy
edit registry/ui/card.tsx 's/rounded-lg /rounded-md /'
expect 1 'the root does not take rounded-lg'

reset_copy
edit registry/ui/card.tsx 's/ hover:shadow-\[var(--shadow-card)\]//'
expect 1 'hover does not apply --shadow-card'

reset_copy
edit registry/ui/card.tsx 's/ hover:-translate-y-0.5//'
expect 1 'hover does not rise 2 px'

reset_copy
edit registry/ui/card.tsx 's/transition-\[box-shadow,transform\]/transition-all/'
expect 1 'does not restrict the transition to box-shadow and transform'

reset_copy
edit registry/ui/card.tsx 's/"group flex w-full/"group flex w-full hover:text-lg/'
expect 1 'hover:text- — hover never resizes the box or the text'

reset_copy
edit registry/ui/card.tsx 's/const cardHeaderClasses = "flex flex-col gap-1.5"/const cardHeaderClasses = "flex flex-col gap-1.5 scale(1.03)"/'
expect 1 'component: scale('

reset_copy
edit registry/ui/card.tsx 's/const cardHeaderClasses = "flex flex-col gap-1.5"/const cardHeaderClasses = "flex flex-col gap-1.5 carousel"/'
expect 1 'component: carousel'

# 3. The default edge and the navy panel.
reset_copy
edit registry/ui/card.tsx 's/border-\[var(--border)\]/border-[var(--info)]/'
expect 1 'component default: does not draw the edge with --border'

reset_copy
edit registry/ui/card.tsx 's/bg-\[var(--info)\] text-\[var(--info-foreground)\]/bg-[var(--info-surface)] text-[var(--info-foreground)]/'
expect 1 'component navy: no bg-[var(--info)]'

reset_copy
edit registry/ui/card.tsx 's/text-\[var(--info-foreground)\]",/text-[var(--foreground)]",/'
expect 1 'component navy: no text-[var(--info-foreground)]'

# 4. The description pair, per variant.
reset_copy
edit registry/ui/card.tsx 's/text-\[var(--muted-foreground)\] group-data/text-[var(--foreground)] group-data/'
expect 1 'component description: does not rest on --muted-foreground'

reset_copy
edit registry/ui/card.tsx 's/ group-data-\[variant=navy\]:text-\[var(--info-foreground)\]//'
expect 1 'component description: keeps --muted-foreground on navy'

reset_copy
edit registry/ui/card.tsx 's/"group flex w-full/"flex w-full/'
expect 1 'the root is not a group'

# 5. The artboard section, matrix by matrix.
reset_copy
edit design/system.html 's/id="card"/id="tarjeta"/'
expect 1 'no <section class="component-section" id="card">'

reset_copy
edit design/system.html 's/class="card is-hover"/class="card"/'
expect 1 'hover sample(s), wanted 1'

reset_copy
edit design/system.html 's/<div class="card" data-variant="navy">/<div class="card">/g'
expect 1 '0 navy card(s), wanted 1'

reset_copy
edit design/system.html 's/class="card-description"/class="card-note"/g'
expect 1 'description(s) and 5 content(s) for 5 cards'

reset_copy
edit design/system.html 's/aria-label="Foto de la última sesión"/aria-label=""/g'
expect 1 'the photo sample has no named image'

reset_copy
edit design/system.html 's|<a class="btn btn-ghost" href="#">Ver detalle</a>|<a class="btn btn-ghost">Ver detalle</a>|'
expect 1 'does not carry two actions in the footer'

# 6. The section CSS.
reset_copy
edit design/system.html 's/  .card{display:flex;/  .card{display:flex; box-shadow:var(--shadow-card);/'
expect 1 'artboard .card: declares a box-shadow at rest'

reset_copy
edit design/system.html 's/border-radius:var(--radius-lg); background:var(--background)/border-radius:var(--radius); background:var(--background)/'
expect 1 'artboard .card: does not declare border-radius:var(--radius-lg)'

reset_copy
edit design/system.html 's/background:var(--info); color:var(--info-foreground)}/background:var(--background); color:var(--info-foreground)}/'
expect 1 'does not declare background:var(--info)'

reset_copy
edit design/system.html 's/box-shadow:var(--shadow-card)}/box-shadow:var(--shadow-list)}/'
expect 1 'artboard .card:hover: does not apply --shadow-card'

reset_copy
edit design/system.html 's/transform:translateY(-2px)/transform:translateY(-4px)/'
expect 1 'artboard .card:hover: does not rise 2 px'

reset_copy
edit design/system.html 's|.card\[data-variant="navy"\] .card-description{color:var(--info-foreground)}|.card[data-variant="navy"] .card-description{color:var(--muted-foreground)}|'
expect 1 'artboard: the navy description does not keep --info-foreground'

reset_copy
edit design/system.html 's/  .card{display:flex;/  .card{display:flex; transform:scale(1.03);/'
expect 1 'a scale() survives in the stylesheet'

# 7. verify_tokens.py measures the pairs.
reset_copy
edit scripts/verify_tokens.py 's/("info-foreground on info", "info-foreground", "info", 4.5)/("info-foreground on info", "info-foreground", "info", 3.0)/'
expect 1 'verify_tokens.py lacks ("info-foreground on info"'

reset_copy
edit scripts/verify_tokens.py 's/("dark info-foreground on info"/("dark navy text on info"/'
expect 1 'the dark navy pair is measured'

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
