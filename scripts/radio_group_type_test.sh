#!/usr/bin/env sh
# A radio group without a name is not a control, and the type is where that
# sentence is strongest: a usage that passes neither aria-label nor
# aria-labelledby must fail to compile, and the failure must be the missing name
# and nothing else. Runs on a copy, never on the working tree.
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
  if [ "$status" = "$1" ] && { [ "$1" = 0 ] || printf '%s\n' "$out" | grep -qF 'is missing in type'; }; then
    report 0 "$2"
  else
    report 1 "$2 (status $status, wanted $1)"
    printf '%s\n' "$out" | sed 's/^/      /'
  fi
  rm -f "$work/registry/ui/sample_usage.tsx"
}

IMPORT='import { RadioGroup, RadioGroupItem } from "./radio-group";
'

case_compile 0 "a radio group named by aria-labelledby compiles" "$IMPORT
export function Sample() {
  return (
    <RadioGroup aria-labelledby=\"sample-name\">
      <span id=\"sample-name\">Turno</span>
      <RadioGroupItem value=\"a\" />
    </RadioGroup>
  );
}"

case_compile 0 "a radio group named by aria-label compiles" "$IMPORT
export function Sample() {
  return (
    <RadioGroup aria-label=\"Turno de la reunión\">
      <RadioGroupItem value=\"a\" />
    </RadioGroup>
  );
}"

case_compile 1 "a radio group with no name is a compile error" "$IMPORT
export function Sample() {
  return (
    <RadioGroup>
      <RadioGroupItem value=\"a\" />
    </RadioGroup>
  );
}"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
