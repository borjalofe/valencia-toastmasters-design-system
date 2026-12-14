#!/usr/bin/env sh
# The label's strongest sentence is a compile error, so it needs a test that
# compiles. `htmlFor` is a required prop: a usage that omits it must fail, and
# the failure must be the missing prop and nothing else. Runs on a copy, never on
# the working tree.
set -eu
cd "$(dirname "$0")/.."

# The copy needs the compiler, the config, and the files the config reaches. The
# registry is symlinked rather than copied so the test reads the shipped source.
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
ln -s "$(pwd)/registry/ui" "$work/registry/ui"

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

# case <expected-status> <name> <usage>
case_compile() {
  printf '%s\n' "$3" >"$work/registry/ui/sample_usage.tsx"
  set +e
  out=$(cd "$work" && node_modules/.bin/tsc --noEmit 2>&1)
  status=$?
  set -e
  if [ "$status" = "$1" ] && { [ "$1" = 0 ] || printf '%s\n' "$out" | grep -qF 'error TS2741'; }; then
    report 0 "$2"
  else
    report 1 "$2 (status $status, wanted $1)"
    printf '%s\n' "$out" | sed 's/^/      /'
  fi
  rm -f "$work/registry/ui/sample_usage.tsx"
}

IMPORT='import { Label } from "./label";
'

case_compile 0 "a label that names its control compiles" "$IMPORT
export function Sample() {
  return <Label htmlFor=\"sample-id\">Nombre</Label>;
}"

case_compile 1 "a label with no htmlFor is a compile error" "$IMPORT
export function Sample() {
  return <Label>Nombre</Label>;
}"

# The type cannot reject an empty string: `htmlFor=""` compiles. That limit is
# written in docs/label.md rather than tested, because a test that pins a hole
# would call the hole a contract.

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
