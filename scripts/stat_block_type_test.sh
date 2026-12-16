#!/usr/bin/env sh
# The StatBlock pins its required parts in the type: items with value and label
# compile, left and right compile; a block without items or an item without a
# label must fail. Runs on a copy, never on the working tree.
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
mkdir -p "$work/registry/blocks"
cp -R registry/ui "$work/registry/ui"
cp -R registry/blocks/stat-block "$work/registry/blocks/stat-block"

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

case_compile() {
  printf '%s\n' "$3" >"$work/registry/blocks/stat-block/sample_usage.tsx"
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
  rm -f "$work/registry/blocks/stat-block/sample_usage.tsx"
}

IMPORT='import { StatBlock } from "./stat-block";
'

case_compile 0 "three stats on the default left variant compile" "$IMPORT
export function Sample() {
  return (
    <StatBlock
      items={[
        { value: \"+12.000\", label: \"Personas formadas desde 2014\" },
        { value: \"48\", label: \"Encuentros al año\" },
        { value: \"18\", label: \"Clubes en la provincia\" },
      ]}
    />
  );
}"

case_compile 0 "a single stat on the right variant compiles" "$IMPORT
export function Sample() {
  return <StatBlock align=\"right\" items={[{ value: \"48\", label: \"Encuentros al año\" }]} />;
}"

case_compile 1 "a stat block without items is a compile error" "$IMPORT
export function Sample() {
  return <StatBlock />;
}"

case_compile 1 "a stat item without label is a compile error" "$IMPORT
export function Sample() {
  return <StatBlock items={[{ value: \"48\" }]} />;
}"

case_compile 1 "an unknown align value is a compile error" "$IMPORT
export function Sample() {
  return <StatBlock align=\"center\" items={[{ value: \"48\", label: \"Encuentros al año\" }]} />;
}"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
