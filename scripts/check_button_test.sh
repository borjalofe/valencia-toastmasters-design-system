#!/usr/bin/env sh
# Fixtures for scripts/check_button.py (issue #5).
#
# The height check is only worth its green when the red is proven: every case
# below mutates a copy of the shipped component or artboard and asserts the
# check fails with the right reason. A check that passes everything is a check
# that measures nothing, and the floor would rot silently.
set -eu

cd "$(dirname "$0")/.."

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

checks=0
failures=0

pass() {
  checks=$((checks + 1))
  printf 'PASS  %s\n' "$1"
}

fail() {
  checks=$((checks + 1))
  failures=$((failures + 1))
  printf 'FAIL  %s\n' "$1"
}

expect_pass() {
  label=$1
  shift
  if out=$(python3 scripts/check_button.py "$@" 2>&1); then
    pass "$label"
  else
    fail "$label: expected exit 0"
    printf '%s\n' "$out" | grep -F "FAIL" | head -3
  fi
}

expect_fail() {
  label=$1
  needle=$2
  shift 2
  if out=$(python3 scripts/check_button.py "$@" 2>&1); then
    fail "$label: expected a failure, got exit 0"
    return
  fi
  case "$out" in
    *"$needle"*) pass "$label" ;;
    *)
      fail "$label: expected the message '$needle'"
      printf '%s\n' "$out" | grep -F "FAIL" | head -3
      ;;
  esac
}

component="$tmp/button.tsx"
artboard="$tmp/system.html"
cp registry/ui/button.tsx "$component"
cp design/system.html "$artboard"

expect_pass "the shipped component and artboard clear the floor" "$component" "$artboard"

sed 's/min-h-11/min-h-[34px]/' registry/ui/button.tsx > "$tmp/floor-34.tsx"
expect_fail "a 34 px floor fails" "renders 34 px" "$tmp/floor-34.tsx"

sed 's/sm: "px-3 py-1.5"/sm: "h-8 px-3 py-1.5"/' registry/ui/button.tsx > "$tmp/size-32.tsx"
expect_fail "a fixed 32 px size fails" "renders 32 px" "$tmp/size-32.tsx"

sed 's/inline-flex min-h-11 shrink-0/inline-flex shrink-0/' registry/ui/button.tsx > "$tmp/no-floor.tsx"
expect_fail "no declared floor fails instead of passing silently" "declares no height at all" "$tmp/no-floor.tsx"

sed 's/min-h-11/min-h-[2.75rem]/' registry/ui/button.tsx > "$tmp/rem-44.tsx"
expect_pass "2.75rem is the same 44 px floor" "$tmp/rem-44.tsx"

sed 's/sm: "px-3 py-1.5"/sm: "h-[3em] px-3 py-1.5"/' registry/ui/button.tsx > "$tmp/em.tsx"
expect_fail "an em height this check cannot resolve fails" "cannot resolve h-[3em]" "$tmp/em.tsx"

sed 's/^        ghost: /        link: /' registry/ui/button.tsx > "$tmp/renamed.tsx"
expect_fail "a renamed variant is missing and the new one is undocumented" "undocumented ['link']" "$tmp/renamed.tsx"

sed 's/sm: "px-3 py-1.5"/xs: "px-2 py-1", sm: "px-3 py-1.5"/' registry/ui/button.tsx > "$tmp/extra-size.tsx"
expect_fail "an undocumented size fails" "expected default, sm, lg" "$tmp/extra-size.tsx"

sed '/^  \.btn-info:hover{/d' design/system.html > "$tmp/artboard-hover.html"
expect_fail "an artboard missing a variant hover fails" "no .btn-info:hover rule" "$component" "$tmp/artboard-hover.html"

sed 's/display:inline-flex; min-height:2.75rem; align-items:center/display:inline-flex; height:2.5rem; align-items:center/' \
  design/system.html > "$tmp/artboard-height.html"
expect_fail "the artboard capping the height fails" "uses height" "$component" "$tmp/artboard-height.html"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$checks" "$failures"
[ "$failures" -eq 0 ]
