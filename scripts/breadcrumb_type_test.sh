#!/usr/bin/env sh
# The breadcrumb pins its parts in the type: a trail of items, a current page
# that is a span, and the collapsed ellipsis compile; an href on the page item,
# which renders a span and is not a link, must fail to compile. Runs on a copy,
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

IMPORT='import {
  Breadcrumb,
  BreadcrumbItem,
  BreadcrumbLink,
  BreadcrumbList,
  BreadcrumbPage,
  BreadcrumbSeparator,
} from "./breadcrumb";
'

case_compile 0 "a full trail compiles" "$IMPORT
export function Sample() {
  return (
    <Breadcrumb>
      <BreadcrumbList>
        <BreadcrumbItem>
          <BreadcrumbLink href=\"/\">Inicio</BreadcrumbLink>
        </BreadcrumbItem>
        <BreadcrumbSeparator />
        <BreadcrumbItem>
          <BreadcrumbPage>Valencia Toastmasters</BreadcrumbPage>
        </BreadcrumbItem>
      </BreadcrumbList>
    </Breadcrumb>
  );
}"

case_compile 0 "the collapsed ellipsis compiles inside the trail" "$IMPORT
import { BreadcrumbEllipsis } from \"./breadcrumb\";
export function Sample() {
  return (
    <BreadcrumbList>
      <BreadcrumbItem>
        <BreadcrumbLink href=\"/\">Inicio</BreadcrumbLink>
      </BreadcrumbItem>
      <BreadcrumbEllipsis />
      <BreadcrumbItem>
        <BreadcrumbPage>Recursos</BreadcrumbPage>
      </BreadcrumbItem>
    </BreadcrumbList>
  );
}"

case_compile 1 "an href on the current page is a compile error" "$IMPORT
export function Sample() {
  return (
    <BreadcrumbItem>
      <BreadcrumbPage href=\"/recursos\">Recursos</BreadcrumbPage>
    </BreadcrumbItem>
  );
}"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
