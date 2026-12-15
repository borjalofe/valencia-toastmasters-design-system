# Select

`registry/ui/select.tsx` wraps the Radix select: the trigger is a field, the
popup is a panel, and the keyboard belongs to the primitive.

## What it renders

| Export | Primitive | Role |
| --- | --- | --- |
| `Select` | `Root` | Holds the value and the open state |
| `SelectTrigger` | `Trigger` | The field the user presses |
| `SelectValue` | `Value` | Shows the chosen label, or the placeholder |
| `SelectContent` | `Portal` + `Content` + `Viewport` | The popup list |
| `SelectGroup` | `Group` | Groups items under a label |
| `SelectLabel` | `Label` | Names a group |
| `SelectItem` | `Item` + `ItemIndicator` + `ItemText` | One option, with its check mark |
| `SelectSeparator` | `Separator` | Divides two groups |

`selectTriggerClasses`, `selectContentClasses` and `selectItemClasses` are
exported alongside the components so a consumer can read the same token list
the checks measure.

## Why not a native select

The OS draws the native list. That means the popup cannot use `--popover`, the
highlighted option cannot use `--accent` / `--accent-foreground`, and the
keyboard contract varies by platform rather than being defined by the page. A
native `<select>` styled at the trigger would look like the design system and
behave like the operating system.

The Radix select keeps the list in the page. It manages `aria-expanded`,
typeahead and roving focus, so arrows, `Enter`, `Esc` and `Home`/`End` all work
without a mouse and without a key handler written here.

`native-select` is v0.2 scope, for the one case this component cannot serve: a
form that must work with no JavaScript at all. There the OS list is the price
of the control opening.

## The trigger is a field

It carries the same layer as `input`:

- boundary `--input`, never `--border`;
- surface `--background`, text `--foreground` at `--text-base`;
- placeholder text in `--muted-foreground` through `data-placeholder`;
- focus ring `outline-3`, offset 2 px, `--ring`;
- `aria-invalid` moves the border to `--destructive` and leaves the ring;
- `disabled` uses `--muted` with `--muted-foreground`;
- a 44 px floor and no fixed height.

Opening the list changes the border colour to `--ring` and nothing else: no
width, no height. The trigger is `w-full`, so the column decides its width, and
a control that grows when it opens moves the form under the pointer.

## The popup is a panel

`--border` is decorative and fails 3:1 against the page, which is why no field
may use it. A panel edge bounds no control, so the popup uses `bg-popover` with
`border-border` and `text-popover-foreground`.

The popup takes its maximum height from `--radix-select-content-available-height`,
the variable Radix publishes for the content with `position="popper"`, and
scrolls with `overflow-y-auto`. A shorter window narrows the panel instead of
pushing the row the keyboard moved to outside it.

The highlighted item is `focus:bg-accent` with `focus:text-accent-foreground`:
the accent pair is what the keyboard moves and what the eye follows. A disabled
item drops its text to `--muted-foreground` and takes no pointer events; it is
never dimmed with opacity, because an item at partial opacity has a contrast
that cannot be measured. The group label is `--muted-foreground`, the separator
is a 1 px `--border` rule, and neither is focusable.

## Keyboard

| Key | Effect |
| --- | --- |
| `↓` / `↑` | Move the highlight through the enabled items |
| `Home` / `End` | Jump to the first or last enabled item |
| `Enter` / `Space` | Choose the highlighted item and close |
| `Esc` | Close without choosing, returning focus to the trigger |
| A printable character | Typeahead to the next item starting with it |

The component adds no `onKeyDown`, no `aria-expanded`, no `role` and no
`tabIndex`: each of those would be a second keyboard model beside the one that
already works.

## Out of scope

- `native-select` (v0.2).
- `combobox` (v0.3).
- A search input inside the select.

## Checks

`scripts/check_select.py` checks the rules below. Its summary says how many
checks it ran and the fixture does not pin that number, so adding a check does
not break the baseline:

- the trigger measured with the shared field contract in
  `scripts/field_contract.py`, with the placeholder requirement rewritten to the
  primitive's `data-placeholder`;
- `w-full` present, `data-[state=open]:border-ring` so the open trigger paints the
  boundary the artboard names, and no width or height declared for the open state;
- the popup on `--popover`, its edge on `--border`, no `border-input`, its maximum
  height on `--radix-select-content-available-height`, no fixed `max-h-<n>`, and
  `overflow-y-auto`;
- the separator's `bg-border` and the group label's `text-muted-foreground` inside
  their own bodies, never by a match elsewhere in the file;
- the item on the accent pair, its disabled state on `--muted-foreground` with
  no `opacity-`;
- every primitive part present, and none of `onKeyDown`, `onKeyUp`,
  `aria-expanded`, `tabIndex`, `role=`, `<input`, `<select`;
- `@radix-ui/react-select` imported and declared in `package.json`;
- the artboard section `#select` with its five named samples in both themes and
  its rules measured for boundary, ring, invalid border, disabled pair, the
  open state, the popup surface, the accent item and the separator.

Comments are stripped before the keyboard scan: the source's own prose may name
a thing the code must not do.

`scripts/check_select_test.sh` breaks one rule at a time on a copy of the shipped
files, each expecting the exact failure.

| Case | Breaks |
| --- | --- |
| Baseline | Nothing: the run passes and the summary reads `RESULT: all <n> checks passed` with no `FAIL` |
| `min-h-9` on the trigger | The 44 px floor |
| `border-border` on the trigger | The `--input` boundary |
| `focus-visible:outline-ring` removed | The focus ring token |
| `outline-none` on the trigger | The prohibition on killing the outline |
| `aria-invalid:border-destructive` removed | The invalid border |
| `disabled:bg-muted` removed | The disabled surface |
| `w-full` removed | The width comes from the column |
| `data-[state=open]:w-40` added | Opening resizes the trigger |
| `data-[state=open]:h-12` added | Opening resizes the trigger |
| `data-[state=open]:size-10` added | Opening resizes the trigger, both axes at once |
| `data-[state=open]:border-ring` removed | The open trigger paints `--ring` |
| `bg-popover` replaced | The popup surface |
| `border-border` → `border-input` in the popup | The field boundary borrowed by a panel |
| The available-height utility replaced by `max-h-72` | The popup height follows the space the viewport leaves |
| `max-h-72` added beside it | No fixed maximum on the popup |
| `overflow-y-auto` removed | A long list scrolls inside the panel |
| `bg-border` removed from `SelectSeparator` | The separator's own colour |
| `bg-border` moved from the separator to the trigger | The separator's own colour, matched anywhere |
| `text-muted-foreground` removed from the group label | The group label's own colour |
| `focus:bg-accent` removed | The accent surface |
| `focus:text-accent-foreground` removed | The accent text |
| `data-[disabled]:text-muted-foreground` removed | The disabled item text |
| `data-[disabled]:opacity-50` added | Opacity used instead of a token |
| `onKeyDown` added | A second keyboard model |
| `aria-expanded` added | The primitive's state set by hand |
| `role="listbox"` added | An ARIA role the primitive provides |
| `<input>` added to the popup | The excluded search field |
| `<select>` added to the popup | The excluded native select |
| The Radix import replaced | The keyboard model |
| The dependency removed from `package.json` | The import resolves nowhere |
| A sample renamed in the artboard | The five named states |
| `width:100%` added to the open rule | Opening changes size |
| The trigger boundary at the artboard | The `--input` boundary |
| The accent item at the artboard | The accent pair |
| `opacity:.5` on the disabled item | Unmeasurable contrast |
| The popup edge at the artboard | The decorative `--border` |

## Running it

```sh
python3 scripts/check_select.py
sh scripts/check_select_test.sh
npm run check
```

The select step runs inside `npm run check` and in CI.
