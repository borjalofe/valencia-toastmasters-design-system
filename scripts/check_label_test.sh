#!/usr/bin/env sh
# The label check is green on the shipped files, which proves nothing on its own:
# a check that cannot fail is folklore. Each case breaks one rule in a copy and
# asserts the check names it. The working tree is never touched.
set -eu
cd "$(dirname "$0")/.."

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT INT TERM

work="$tmp/work"
reset_copy() {
  rm -rf "$work"
  mkdir -p "$work/scripts" "$work/registry/ui" "$work/design"
  cp scripts/check_label.py scripts/artboard_css.py "$work/scripts/"
  cp registry/ui/label.tsx "$work/registry/ui/"
  cp design/system.html "$work/design/"
}

edit() {
  file=$1
  shift
  sed -e "$@" "$work/$file" >"$work/edited"
  mv "$work/edited" "$work/$file"
}

pass=0
fail=0
expect() {
  want=$1
  name=$2
  if out=$( (cd "$work" && python3 scripts/check_label.py "registry/ui/label.tsx" "design/system.html") 2>&1 ); then
    status=0
  else
    status=$?
  fi
  if [ "$status" = "$want" ] && printf '%s\n' "$out" | grep -qF -- "$name"; then
    pass=$((pass + 1))
    printf 'PASS  %s\n' "$name"
  else
    fail=$((fail + 1))
    printf 'FAIL  %s\n' "$name"
    printf '%s\n' "$out" | sed -n '/RESULT/,$p' | sed 's/^/      /'
    [ "$status" = "$want" ] || printf '      expected status %s, got %s\n' "$want" "$status"
  fi
}

reset_copy
expect 0 "RESULT: all"

reset_copy
edit registry/ui/label.tsx 's/^  htmlFor: string$/  htmlFor?: string/'
expect 1 "component: htmlFor is optional, so a label can name nothing"

reset_copy
edit registry/ui/label.tsx 's/      htmlFor={htmlFor}//'
expect 1 "component: does not render htmlFor={htmlFor}"

reset_copy
edit registry/ui/label.tsx 's/"text-foreground text-sm font-semibold"/"text-foreground font-semibold"/'
expect 1 "component: no text-sm"

reset_copy
edit registry/ui/label.tsx 's/ aria-hidden="true"//'
expect 1 "component: the marker is not aria-hidden, so a screen reader says asterisk"

reset_copy
edit registry/ui/label.tsx 's|<span className="sr-only"> ({requiredText})</span>||'
expect 1 "component: no sr-only text, so the marker rests on colour alone"

reset_copy
edit registry/ui/label.tsx 's/"select-none",/"select-none", "transition-colors",/'
expect 1 "component: transition-colors"

reset_copy
edit design/system.html 's/variant-name">label sola/variant-name">etiqueta sola/g'
expect 1 "artboard: no sample named label sola"

reset_copy
# Only the dark matrix loses the name. A section-wide search would stay green and
# certify a theme it never read.
awk 'BEGIN{dark=0} /<section class="component-section" id="label"/{inlabel=1} inlabel && /<div class="matrix dark"/{dark=1} dark && !renamed && sub(/variant-name">label sola/,"variant-name\">etiqueta sola") {renamed=1} {print}' \
  "$work/design/system.html" >"$work/edited"
mv "$work/edited" "$work/design/system.html"
expect 1 "artboard: no sample named label sola in dark"

reset_copy
edit design/system.html 's/for="lbl-a"/for="lbl-nowhere"/'
expect 1 'artboard: for="lbl-nowhere" points at no id in the section'

reset_copy
edit design/system.html 's/^  .sr-only{.*$//'
expect 1 "artboard: no .sr-only rule, so the alternate text would be visible"

reset_copy
edit design/system.html 's/color:var(--foreground); margin-bottom:.375rem}/margin-bottom:.375rem}/'
expect 1 "artboard .label: does not declare color:var(--foreground)"

reset_copy
edit design/system.html 's/aria-required="true"//g'
expect 1 "artboard: the required sample does not mark its control aria-required"

reset_copy
edit design/system.html 's/^  .label-row{display:flex;/  .label-row{display:block;/'
expect 1 "artboard .label-row: is not a centred flex row"

reset_copy
edit design/system.html 's/^  .label{display:block;/  .label{transition:color .2s; display:block;/'
expect 1 "declares transition, which is a moving label"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = "0" ]
