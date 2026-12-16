#!/usr/bin/env sh
# The separator ships two orientations and one decorative switch, so the type
# is where they are pinned: the default decorative rule, both orientations and
# the semantic variant compile, and an orientation nobody ships must fail to
# compile. Runs on a copy, never on the working tree.
set -eu
cd "$(dirname "$0")/.."

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT INT TERM

if [ ! -x node_modules/.bin/tsc ]; then
  printf 'RESULT: skipped, no local tsc; run npm ci first\n'
  exit 0
fi

cp tsconfig.json package.json "$work/"
cp -R lib "$work/"
ln -s "$(pwd)/node_modules" "$work/node_modules"
mkdir -p "$work/registry"
cp -R registry/ui "$work/registry/ui"

pass=0
fail=0

report() {
  if [ "$1" = 0 ]; then
    pass=$((pass + 1))
    printf 'PASS  %s\n' "$2"
  else
    fail=$((fail + 1))
    printf 'FAIL  %s\n' "$2"
  fi
}

# case_compile <expected-status> <name> <usage>
case_compile() {
  printf '%s\n' "$3" >"$work/registry/ui/sample_usage.tsx"
  set +e
  out=$(cd "$work" && node_modules/.bin/tsc --noEmit 2>&1)
  status=$?
  set -e
  if [ "$status" = "$1" ] && { [ "$1" = 0 ] || printf '%s\n' "$out" | grep -qE 'is missing in type|is not assignable to type'; }; then
    report 0 "$2"
  else
    report 1 "$2 (status $status, wanted $1)"
    printf '%s\n' "$out" | sed 's/^/      /'
  fi
  rm -f "$work/registry/ui/sample_usage.tsx"
}

IMPORT='import { Separator } from "./separator";
'

case_compile 0 "a default separator compiles without props" "$IMPORT
export function Sample() {
  return <Separator />;
}"

case_compile 0 "both orientations and the semantic variant compile" "$IMPORT
export function Sample() {
  return (
    <div>
      <Separator orientation=\"vertical\" decorative={false} />
      <Separator decorative={false} />
    </div>
  );
}"

case_compile 1 "an orientation nobody ships is a compile error" "$IMPORT
export function Sample() {
  return <Separator orientation=\"diagonal\" />;
}"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
