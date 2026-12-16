#!/usr/bin/env sh
# The HeroBanner pins its required parts in the type: title and cta compile,
# with or without an image; a hero without cta or without title must fail to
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
mkdir -p "$work/registry/blocks"
cp -R registry/ui "$work/registry/ui"
cp -R registry/blocks/hero-banner "$work/registry/blocks/hero-banner"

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
  printf '%s\n' "$3" >"$work/registry/blocks/hero-banner/sample_usage.tsx"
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
  rm -f "$work/registry/blocks/hero-banner/sample_usage.tsx"
}

IMPORT='import { HeroBanner } from "./hero-banner";
'

case_compile 0 "a hero with an image and description compiles" "$IMPORT
export function Sample() {
  return (
    <HeroBanner
      title=\"Aprende a hablar en público\"
      description=\"Un club para practicar cada semana.\"
      image={{ src: \"/fotos/encuentro.jpg\", alt: \"Socios en una reunión\" }}
      cta={{ label: \"Inscribirme\", href: \"/inscripcion\" }}
    />
  );
}"

case_compile 0 "a hero without an image compiles on the plain surface" "$IMPORT
export function Sample() {
  return <HeroBanner title=\"Aprende a hablar en público\" cta={{ label: \"Inscribirme\", href: \"/inscripcion\" }} />;
}"

case_compile 1 "a hero without cta is a compile error" "$IMPORT
export function Sample() {
  return <HeroBanner title=\"Aprende a hablar en público\" />;
}"

case_compile 1 "a hero without title is a compile error" "$IMPORT
export function Sample() {
  return <HeroBanner cta={{ label: \"Inscribirme\", href: \"/inscripcion\" }} />;
}"

printf '\nRESULT: %s case(s), %s failure(s)\n' "$((pass + fail))" "$fail"
[ "$fail" = 0 ]
