#!/usr/bin/env sh
# Regression for the check chain (V01-03).
#
# Green: `npm run check` exits 0 and announces every available step.
# Red: a token desynced between design/system.md and preset/tokens.css makes it
# exit 1 with the exact failing check, and the chain stops there instead of
# running the later steps or printing the final all-clear line.
# Workflow statics: no secrets, no OS matrix, least privilege, a single
# pull_request trigger and the Check Tokens job name.
#
# The token table is restored byte-identical on exit, including on failure.
set -eu
cd "$(dirname "$0")/.."

work=$(mktemp -d)
trap 'cp "$work/system.md" design/system.md 2>/dev/null || true; rm -rf "$work"' EXIT INT TERM
cp design/system.md "$work/system.md"

echo "1. green run"
out=$(sh scripts/check.sh)
printf '%s\n' "$out" | grep -q '^== tokens =='
printf '%s\n' "$out" | grep -q '^== artboard =='
printf '%s\n' "$out" | grep -q '^== button height =='
printf '%s\n' "$out" | grep -q '^== input contract =='
printf '%s\n' "$out" | grep -q '^== textarea contract =='
printf '%s\n' "$out" | grep -q '^== label contract =='
printf '%s\n' "$out" | grep -q '^== select contract =='
printf '%s\n' "$out" | grep -q '^== checkbox contract =='
printf '%s\n' "$out" | grep -q '^== radio group contract =='
printf '%s\n' "$out" | grep -q '^== alert contract =='
printf '%s\n' "$out" | grep -q '^== card contract =='
printf '%s\n' "$out" | grep -q '^== badge contract =='
printf '%s\n' "$out" | grep -q '^== separator contract =='
printf '%s\n' "$out" | grep -q '^== breadcrumb contract =='
printf '%s\n' "$out" | grep -q '^== site header contract =='
printf '%s\n' "$out" | grep -q '^== hero banner contract =='
printf '%s\n' "$out" | grep -q '^== stat block contract =='
printf '%s\n' "$out" | grep -q '^== callout contract =='
printf '%s\n' "$out" | grep -q '^== types vitest =='
printf '%s\n' "$out" | awk '/^== types ==$/ { types = NR } /^== types vitest ==$/ { test = NR } END { exit !(types && test && test > types) }'
printf '%s\n' "$out" | grep -q 'all available checks passed'

echo "2. red run stops the chain on the token step"
python3 - <<'PY'
lines = open("design/system.md").read().splitlines(keepends=True)
kept = [line for line in lines if not line.startswith("| `--ring` |")]
assert len(kept) == len(lines) - 1, "the --ring row is not where this test expects it"
open("design/system.md", "w").writelines(kept)
PY
set +e
out=$(sh scripts/check.sh 2>&1)
rc=$?
set -e
[ "$rc" -eq 1 ]
printf '%s\n' "$out" | grep -q 'FAIL  1 token(s) declared but undocumented: --ring'
printf '%s\n' "$out" | grep -q 'RESULT: 1 failure(s) out of'
! printf '%s\n' "$out" | grep -q '^== artboard =='
! printf '%s\n' "$out" | grep -q 'all available checks passed'
cp "$work/system.md" design/system.md
cmp -s "$work/system.md" design/system.md

echo "3. workflow statics"
for forbidden in 'secrets\.' 'matrix:' 'Design system checks' '^  push:'; do
  if grep -q "$forbidden" .github/workflows/verify-tokens.yml; then
    echo "FAIL  the workflow must not contain: $forbidden"
    exit 1
  fi
done
grep -q 'contents: read' .github/workflows/verify-tokens.yml
grep -q '^    name: Check Tokens$' .github/workflows/verify-tokens.yml
grep -q '^  pull_request:$' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_button.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_button_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_input.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_input_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_textarea.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_textarea_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_label.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_label_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/label_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_select.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_select_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_checkbox.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_checkbox_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_radio_group.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_radio_group_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/radio_group_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_switch.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_switch_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/switch_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_alert.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_alert_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/alert_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_card.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_card_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/card_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_badge.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_badge_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/badge_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_separator.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_separator_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/separator_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_breadcrumb.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_breadcrumb_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/breadcrumb_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_site_header.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_site_header_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/site_header_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_hero_banner.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_hero_banner_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/hero_banner_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_stat_block.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_stat_block_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/stat_block_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'python3 scripts/check_callout.py' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/check_callout_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/callout_type_test.sh' .github/workflows/verify-tokens.yml
grep -q 'sh scripts/verify_tokens_test.sh' .github/workflows/verify-tokens.yml
grep -q 'npm ci' .github/workflows/verify-tokens.yml
grep -q 'npx tsc --noEmit' .github/workflows/verify-tokens.yml
grep -q '^      - name: Run Vitest type tests$' .github/workflows/verify-tokens.yml
grep -q '^        run: npm test$' .github/workflows/verify-tokens.yml
awk '/run: npx tsc --noEmit/ { tsc = NR } /run: npm test/ { test = NR } END { exit !(tsc && test && test > tsc) }' .github/workflows/verify-tokens.yml

echo "OK check chain"
