[![make.fun](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/afox63375-maker/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/afox63375-maker/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

# Restart Now, Resentfully

A make.fun entry for "Restart Required to Update: The Honest One-Line Popup":
one plain-text line, at most 199 characters, written the way the update
popup would sound if it ever told the truth.

The line gives the popup a countdown, makes it confess that it waited for
the worst possible moment — 40 unsaved tabs, a spreadsheet, and a
half-written "per my last email" all on the line — and then offers the
two buttons every user already knows are the same button: restart now,
or restart now, resentfully.

## Run

```sh
python3 main.py
```

This writes the line (no trailing newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt`
when that variable is set, and to `/output/entry.txt` otherwise. The
program validates the 1–199 character, single-line, non-blank gate before
writing and asserts the file reads back exactly as written. Python
standard library only; no network, no inputs, deterministic output.
