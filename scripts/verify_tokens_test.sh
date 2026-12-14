#!/usr/bin/env sh
# The prohibition of white on --highlight-strong is a claim about the shipped
# sheet. A claim nobody can falsify is folklore, so this proves the verifier
# fails when a sheet change would make the pair usable.
set -eu
cd "$(dirname "$0")/.."

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT INT TERM

mkdir -p "$tmp/scripts" "$tmp/preset" "$tmp/design"
cp scripts/verify_tokens.py "$tmp/scripts/"
cp preset/tokens.css "$tmp/preset/"
cp design/system.md design/system.html "$tmp/design/"

run() {
  if (cd "$tmp" && python3 scripts/verify_tokens.py >"$tmp/out" 2>&1); then
    status=0
  else
    status=$?
  fi
  cat "$tmp/out"
  return "$status"
}

pass=0
fail=0
check() {
  if [ "$2" = "0" ]; then
    pass=$((pass + 1))
    printf 'PASS  %s\n' "$1"
  else
    fail=$((fail + 1))
    printf 'FAIL  %s\n' "$1"
  fi
}

out=$(run 2>/dev/null || true)
[ "$(printf '%s\n' "$out" | grep -c 'white on highlight-strong = 1.99:1')" = "2" ]
check "the shipped sheet measures the pair at 1.99:1 in both themes" "$?"
printf '%s\n' "$out" | grep -q 'RESULT: all .* checks passed'
check "the shipped sheet passes" "$?"

# A gold dark enough for white to clear 4.5:1 is exactly the change the rule
# exists to refuse. The artboard is a standalone file, so it carries the palette
# itself; it moves with the sheet or the mirror failure would mask the point.
for file in "$tmp/preset/tokens.css" "$tmp/design/system.html"; do
  sed -e 's/#dcb33b/#6b4a00/g' "$file" >"$tmp/edited"
  mv "$tmp/edited" "$file"
done

if out=$(run 2>/dev/null); then
  status=0
else
  status=$?
fi
[ "$status" = "1" ]
check "a usable white-on-gold pair exits 1" "$?"
printf '%s\n' "$out" | grep -q 'FAIL  light: white on highlight-strong = 8.06:1'
check "the failure names the light pair and its new ratio" "$?"
printf '%s\n' "$out" | grep -q 'FAIL  dark: white on highlight-strong = 8.06:1'
check "the failure names the dark pair and its new ratio" "$?"
printf '%s\n' "$out" | grep -qE '^RESULT: [1-9][0-9]* failure\(s\) out of [0-9]+ checks$'
check "the run reports failures and still counts every check" "$?"

# The input boundary is a non-text pair, so its floor is 3:1 rather than 4.5:1,
# and the artboard mirrors the palette. Darkening --input in both places leaves
# the mirror green, which is exactly the state where a pair can go unmeasured:
# the point of the case is that the verifier still fails and names the ratio.
cp preset/tokens.css "$tmp/preset/"
cp design/system.html "$tmp/design/"
for file in "$tmp/preset/tokens.css" "$tmp/design/system.html"; do
  sed -e 's/--input: #6f93a8/--input: #2f3a41/' -e 's/--input:#6f93a8/--input:#2f3a41/' "$file" >"$tmp/edited"
  mv "$tmp/edited" "$file"
done

if out=$(run 2>/dev/null); then
  status=0
else
  status=$?
fi
[ "$status" = "1" ]
check "a darkened --input exits 1 even when the artboard mirrors it" "$?"
printf '%s\n' "$out" | grep -q 'FAIL  dark: dark input on background = 1.29:1'
check "the failure names the dark input pair and its new ratio" "$?"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = "0" ]
