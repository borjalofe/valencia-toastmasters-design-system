#!/usr/bin/env sh
# The Callout pins its required parts in the type: a variant, a title and a
# body compile with and without the optional CTA; a callout without a variant,
# title, body or a CTA without href must fail. Runs on a copy, never on the
# working tree.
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
cp -R registry/blocks/callout "$work/registry/blocks/callout"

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
  printf '%s\n' "$3" >"$work/registry/blocks/callout/sample_usage.tsx"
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
  rm -f "$work/registry/blocks/callout/sample_usage.tsx"
}

IMPORT='import { Callout } from "./callout";
'

case_compile 0 "an info callout without CTA compiles" "$IMPORT
export function Sample() {
  return (
    <Callout
      variant=\"info\"
      title=\"Inscripciones abiertas\"
      body=\"El formulario cierra el viernes 30 a las 18:00.\"
    />
  );
}"

case_compile 0 "a highlight callout with CTA compiles" "$IMPORT
export function Sample() {
  return (
    <Callout
      variant=\"highlight\"
      title=\"Destacado del mes\"
      body=\"El taller de evaluación abre el calendario de marzo.\"
      cta={{ label: \"Inscribirme\", href: \"#inscripcion\" }}
    />
  );
}"

case_compile 1 "a callout without variant is a compile error" "$IMPORT
export function Sample() {
  return <Callout title=\"Aviso\" body=\"Contenido\" />;
}"

case_compile 1 "a callout without title is a compile error" "$IMPORT
export function Sample() {
  return <Callout variant=\"warning\" body=\"Contenido\" />;
}"

case_compile 1 "a callout without body is a compile error" "$IMPORT
export function Sample() {
  return <Callout variant=\"success\" title=\"Aviso\" />;
}"

case_compile 1 "an unknown variant is a compile error" "$IMPORT
export function Sample() {
  return <Callout variant=\"destructive\" title=\"Aviso\" body=\"Contenido\" />;
}"

case_compile 1 "a CTA without href is a compile error" "$IMPORT
export function Sample() {
  return (
    <Callout
      variant=\"info\"
      title=\"Aviso\"
      body=\"Contenido\"
      cta={{ label: \"Inscribirme\" }}
    />
  );
}"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
