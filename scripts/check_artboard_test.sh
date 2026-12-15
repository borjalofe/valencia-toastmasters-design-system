#!/bin/sh
# Pin the behaviour of scripts/check_artboard.py.
#
# The artboard check is green today because no component is published yet, so a
# passing run proves nothing about whether it bites. This test builds throwaway
# trees that do publish components and asserts the four ways the documentation
# can rot: a published slug with no section, a published slug whose section lost
# its id, a section documenting a slug the registry does not publish, and a
# section without the token list that makes it documentation. It also covers the ways a
# page stops being self-contained: a remote script, a remote @import, a protocol-relative
# image and an external frame.
#
# Run: sh scripts/check_artboard_test.sh

set -eu
cd "$(dirname "$0")/.."
root=$(pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT INT TERM

pass() { printf 'ok    %s\n' "$*"; }
fail() { printf 'FAIL  %s\n' "$*" >&2; exit 1; }

# --- helpers ---------------------------------------------------------------

# tree <dir> <slug>...  a repository copy that publishes the given slugs
tree() {
  dir=$1
  shift
  rm -rf "$dir"
  mkdir -p "$dir/scripts" "$dir/design" "$dir/registry/ui"
  cp "$root/scripts/check_artboard.py" "$dir/scripts/"
  for slug in "$@"; do
    : > "$dir/registry/ui/$slug.tsx"
  done
}

# page <file> [section]...  the smallest self-contained artboard around them
page() {
  file=$1
  shift
  {
    printf '<!DOCTYPE html>\n<html lang="es">\n<head><meta charset="utf-8"><title>fixture</title></head>\n<body>\n<main>\n'
    for part in "$@"; do printf '%s\n' "$part"; done
    printf '</main>\n</body>\n</html>\n'
  } > "$file"
}

# section <slug>  one complete component section
section() {
  printf '<section class="component-section" id="%s">
  <h2>%s</h2>
  <p class="component-section-desc">Componente de marca.</p>
  <div data-theme="light"><button>Enviar</button></div>
  <div data-theme="dark"><button>Enviar</button></div>
  <ul class="component-tokens"><li><code>--primary</code></li><li><code>--radius-md</code></li></ul>
</section>' "$1" "$1"
}

# check <dir>  run the artboard check, leaving its output in $tmp/out and $code
check() {
  code=0
  python3 "$1/scripts/check_artboard.py" > "$tmp/out" 2>&1 || code=$?
}

# expects <pattern>  the last run must mention the pattern
expects() {
  grep -qF -- "$1" "$tmp/out" || {
    sed 's/^/      /' "$tmp/out" >&2
    fail "output does not mention: $1"
  }
}

# --- 1. the real tree ------------------------------------------------------

check "$root"
[ "$code" -eq 0 ] || { sed 's/^/      /' "$tmp/out" >&2; fail "the repository artboard does not pass"; }
expects 'RESULT: all'
pass "the repository artboard passes"

if [ -d "$root/registry" ] && [ -n "$(find "$root/registry" -name '*.tsx' -print -quit 2>/dev/null)" ]; then
  published=$(find "$root/registry" -name '*.tsx' | wc -l | tr -d ' ')
else
  published=0
fi
expects "published slugs: $published"
pass "it reports $published published slug(s) today"

# --- 2. a complete section for a published slug ----------------------------

tree "$tmp/green" button
page "$tmp/green/design/system.html" "$(section button)"
check "$tmp/green"
[ "$code" -eq 0 ] || { sed 's/^/      /' "$tmp/out" >&2; fail "a complete section was rejected"; }
expects 'lists 2 token(s)'
expects 'RESULT: all'
pass "a published slug with a complete section passes"

# --- 3. a section that lost its id -----------------------------------------

tree "$tmp/no-id" button
page "$tmp/no-id/design/system.html" "$(section button | sed 's/ id="button"//')"
check "$tmp/no-id"
[ "$code" -eq 1 ] || fail "removing the id left exit $code, expected 1"
expects 'published slug(s) with no section: button'
pass "a section without its id fails and names the slug"

# --- 4. a section documenting an unpublished slug --------------------------

tree "$tmp/orphan" 
page "$tmp/orphan/design/system.html" "$(section button)"
check "$tmp/orphan"
[ "$code" -eq 1 ] || fail "an orphan section left exit $code, expected 1"
expects 'section(s) documenting unpublished slug(s): button'
pass "an unpublished slug in the artboard fails and names it"

# --- 5. a section with no token list ---------------------------------------

tree "$tmp/no-tokens" button
page "$tmp/no-tokens/design/system.html" "$(section button | sed '/component-tokens/d')"
check "$tmp/no-tokens"
[ "$code" -eq 1 ] || fail "a section without tokens left exit $code, expected 1"
expects 'has no ul.component-tokens token list'
pass "a section without its token list fails"

# --- 6. a section with no dark sample --------------------------------------

tree "$tmp/no-dark" button
page "$tmp/no-dark/design/system.html" "$(section button | sed '/data-theme="dark"/d')"
check "$tmp/no-dark"
[ "$code" -eq 1 ] || fail "a section without a dark sample left exit $code, expected 1"
expects 'has no [data-theme="dark"] sample'
pass "a section without its dark sample fails"

# --- 7. an external resource ----------------------------------------------

tree "$tmp/external" button
page "$tmp/external/design/system.html" "$(section button)" '<script src="https://example.com/artboard.js"></script>'
check "$tmp/external"
[ "$code" -eq 1 ] || fail "a remote script left exit $code, expected 1"
expects 'external resource(s)'
expects 'https://example.com/artboard.js'
pass "a remote script fails and is named"

# --- 8. an unbalanced tag --------------------------------------------------

tree "$tmp/unbalanced" button
page "$tmp/unbalanced/design/system.html" "$(section button | sed 's|</section>||')"
check "$tmp/unbalanced"
[ "$code" -eq 1 ] || fail "an unbalanced tag left exit $code, expected 1"
expects 'unbalanced tag'
pass "an unclosed section fails"

# --- 9. an empty registry: the state of V01-04 -----------------------------

mkdir -p "$tmp/empty/scripts" "$tmp/empty/design"
cp "$root/scripts/check_artboard.py" "$tmp/empty/scripts/"
page "$tmp/empty/design/system.html"
check "$tmp/empty"
[ "$code" -eq 0 ] || { sed 's/^/      /' "$tmp/out" >&2; fail "an empty registry did not pass"; }
expects 'published slugs: 0'
pass "no published component means no section to miss"

# --- 10. a remote @import in the styles ------------------------------------

tree "$tmp/at-import" button
page "$tmp/at-import/design/system.html" "$(section button)" '<style>@import "https://fonts.example/x.css";</style>'
check "$tmp/at-import"
[ "$code" -eq 1 ] || fail "a remote @import left exit $code, expected 1"
expects 'remote url() or @import in the styles'
pass "a remote @import fails"

# --- 11. a protocol-relative image -----------------------------------------

tree "$tmp/proto-rel" button
page "$tmp/proto-rel/design/system.html" "$(section button)" '<img src="//cdn.example.com/x.png" alt="muestra">'
check "$tmp/proto-rel"
[ "$code" -eq 1 ] || fail "a protocol-relative img left exit $code, expected 1"
expects 'external resource(s)'
expects '//cdn.example.com/x.png'
pass "a protocol-relative resource fails and is named"

# --- 12. an external frame -------------------------------------------------

tree "$tmp/iframe" button
page "$tmp/iframe/design/system.html" "$(section button)" '<iframe src="https://example.com/embed"></iframe>'
check "$tmp/iframe"
[ "$code" -eq 1 ] || fail "an external iframe left exit $code, expected 1"
expects 'external resource(s)'
expects 'https://example.com/embed'
pass "an external iframe fails and is named"

# --- 13. eyebrows that ascend pass ----------------------------------------

tree "$tmp/eyebrows" button
page "$tmp/eyebrows/design/system.html" \
  '<span class="eyebrow">01 · Marca</span>' \
  '<section class="component-section" id="button"><span class="eyebrow">02 · Campos</span>
  <h2>button</h2>
  <p class="component-section-desc">Componente de marca.</p>
  <div data-theme="light"><button>Enviar</button></div>
  <div data-theme="dark"><button>Enviar</button></div>
  <ul class="component-tokens"><li><code>--primary</code></li></ul>
</section>' \
  '<span class="eyebrow">03 · Editorial</span>' \
  '<span class="eyebrow">sin número</span>'
check "$tmp/eyebrows"
[ "$code" -eq 0 ] || { sed 's/^/      /' "$tmp/out" >&2; fail "ascending eyebrows were rejected"; }
expects '3 numbered eyebrow(s) ascend 01..03 with no repeat or gap'
pass "numbered eyebrows in ascending order pass"

# --- 14. eyebrows out of order: the state before this issue ----------------

tree "$tmp/eyebrows-swapped"
page "$tmp/eyebrows-swapped/design/system.html" \
  '<span class="eyebrow">01 · Marca</span>' \
  '<span class="eyebrow">03 · Campos</span>' \
  '<span class="eyebrow">02 · Campos</span>'
check "$tmp/eyebrows-swapped"
[ "$code" -eq 1 ] || fail "swapped eyebrows left exit $code, expected 1"
expects 'eyebrow numbers do not ascend from 01 without repeats or gaps'
expects '03 at line 7, 02 at line 8'
pass "a swapped eyebrow number fails and names the lines"

# --- 15. a repeated eyebrow and a gap --------------------------------------

for pair in '01 01:repeated' '01 03:gap'; do
  numbers=$(printf '%s' "${pair%%:*}")
  what=${pair##*:}
  tree "$tmp/eyebrows-$what"
  set -- $numbers
  page "$tmp/eyebrows-$what/design/system.html" \
    "<span class=\"eyebrow\">$1 · Marca</span>" \
    "<span class=\"eyebrow\">$2 · Campos</span>"
  check "$tmp/eyebrows-$what"
  [ "$code" -eq 1 ] || fail "a $what in the eyebrows left exit $code, expected 1"
  expects 'eyebrow numbers do not ascend from 01 without repeats or gaps'
done
pass "a repeated number and a skipped number both fail"

printf '\nRESULT: all artboard check behaviours hold\n'
