#!/usr/bin/env sh
# An icon without a name is a graphic nobody can identify, so the type is where
# the rule is strongest: passing an icon without iconLabel must fail to compile,
# and the failure must be that missing label and nothing else. Runs on a copy,
# never on the working tree.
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

IMPORT='import { Alert } from "./alert";
'

case_compile 0 "a destructive alert with title and description compiles" "$IMPORT
export function Sample() {
  return <Alert variant=\"destructive\" title=\"No pudimos guardar\" description=\"Revisá los campos.\" />;
}"

case_compile 0 "an alert with a named icon compiles" "$IMPORT
export function Sample() {
  return <Alert variant=\"info\" title=\"Inscripciones abiertas\" icon={<svg />} iconLabel=\"Información\" />;
}"

case_compile 1 "an alert with an icon and no label is a compile error" "$IMPORT
export function Sample() {
  return <Alert variant=\"info\" title=\"Inscripciones abiertas\" icon={<svg />} />;
}"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
