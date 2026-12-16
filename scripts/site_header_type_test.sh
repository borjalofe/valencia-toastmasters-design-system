#!/usr/bin/env sh
# The SiteHeader pins its parts in the type: navigation items with nested
# links and an optional brand compile; an item without href and a header
# without items must fail to compile. Runs on a copy, never on the working tree.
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
cp -R registry/blocks/site-header "$work/registry/blocks/site-header"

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
  printf '%s\n' "$3" >"$work/registry/blocks/site-header/sample_usage.tsx"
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
  rm -f "$work/registry/blocks/site-header/sample_usage.tsx"
}

IMPORT='import { SiteHeader, type SiteNavItem } from "./site-header";
'

case_compile 0 "a header with a nested submenu compiles" "$IMPORT
const items: SiteNavItem[] = [
  { label: \"El club\", href: \"/el-club\", children: [{ label: \"Historia\", href: \"/el-club/historia\" }] },
  { label: \"Recursos\", href: \"/recursos\" },
];
export function Sample() {
  return <SiteHeader items={items} />;
}"

case_compile 0 "the brand and the search label are replaceable" "$IMPORT
export function Sample() {
  return (
    <SiteHeader
      items={[{ label: \"Recursos\", href: \"/recursos\" }]}
      brand={{ label: \"Toastmasters\", href: \"/inicio\" }}
      searchLabel=\"Buscar en el club\"
    />
  );
}"

case_compile 1 "a navigation item without href is a compile error" "$IMPORT
export function Sample() {
  return <SiteHeader items={[{ label: \"Recursos\" }]} />;
}"

case_compile 1 "a header without items is a compile error" "$IMPORT
export function Sample() {
  return <SiteHeader />;
}"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
