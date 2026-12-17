#!/usr/bin/env sh
# Single verification entry point for this repository (issue #3).
#
# Every step prints its own name. A failing step stops the chain and the script
# exits with that step's exit code, so `npm run check` is a faithful proxy for
# the checks CI runs. A step whose inputs do not exist yet is skipped with a
# visible note: skipping must never look like passing.
set -eu

cd "$(dirname "$0")/.."

step() {
  printf '\n== %s ==\n' "$1"
  shift
  "$@"
}

step "tokens" python3 scripts/verify_tokens.py

if [ -f scripts/check_artboard.py ]; then
  step "artboard" python3 scripts/check_artboard.py
else
  printf '\n== artboard == skipped: scripts/check_artboard.py arrives with V01-04 (issue #4)\n'
fi

step "button height" python3 scripts/check_button.py

step "input contract" python3 scripts/check_input.py

step "textarea contract" python3 scripts/check_textarea.py
step "label contract" python3 scripts/check_label.py
step "select contract" python3 scripts/check_select.py
step "checkbox contract" python3 scripts/check_checkbox.py
step "radio group contract" python3 scripts/check_radio_group.py
step "switch contract" python3 scripts/check_switch.py
step "alert contract" python3 scripts/check_alert.py
step "card contract" python3 scripts/check_card.py
step "badge contract" python3 scripts/check_badge.py
step "separator contract" python3 scripts/check_separator.py
step "breadcrumb contract" python3 scripts/check_breadcrumb.py
step "site header contract" python3 scripts/check_site_header.py
step "hero banner contract" python3 scripts/check_hero_banner.py
step "stat block contract" python3 scripts/check_stat_block.py
step "callout contract" python3 scripts/check_callout.py

if [ -x node_modules/.bin/tsc ]; then
  step "types" node_modules/.bin/tsc --noEmit
  step "types vitest" npm test
  step "label type" sh scripts/label_type_test.sh
  step "radio group type" sh scripts/radio_group_type_test.sh
  step "switch type" sh scripts/switch_type_test.sh
  step "alert type" sh scripts/alert_type_test.sh
  step "card type" sh scripts/card_type_test.sh
  step "badge type" sh scripts/badge_type_test.sh
  step "separator type" sh scripts/separator_type_test.sh
  step "breadcrumb type" sh scripts/breadcrumb_type_test.sh
  step "site header type" sh scripts/site_header_type_test.sh
  step "hero banner type" sh scripts/hero_banner_type_test.sh
  step "stat block type" sh scripts/stat_block_type_test.sh
  step "callout type" sh scripts/callout_type_test.sh
else
  printf '\n== types == skipped: no local tsc, run npm ci first\n'
  printf '\n== types vitest == skipped: no local dependencies, run npm ci first\n'
  printf '\n== label type == skipped: no local tsc, run npm ci first\n'
  printf '\n== radio group type == skipped: no local tsc, run npm ci first\n'
  printf '\n== switch type == skipped: no local tsc, run npm ci first\n'
  printf '\n== alert type == skipped: no local tsc, run npm ci first\n'
  printf '\n== card type == skipped: no local tsc, run npm ci first\n'
  printf '\n== badge type == skipped: no local tsc, run npm ci first\n'
  printf '\n== separator type == skipped: no local tsc, run npm ci first\n'
  printf '\n== breadcrumb type == skipped: no local tsc, run npm ci first\n'
  printf '\n== site header type == skipped: no local tsc, run npm ci first\n'
  printf '\n== hero banner type == skipped: no local tsc, run npm ci first\n'
  printf '\n== stat block type == skipped: no local tsc, run npm ci first\n'
  printf '\n== callout type == skipped: no local tsc, run npm ci first\n'
fi

if [ -x node_modules/.bin/shadcn ]; then
  step "registry build" node_modules/.bin/shadcn build
else
  printf '\n== registry build == skipped: the shadcn CLI arrives with V01-24\n'
fi

printf '\nall available checks passed\n'
