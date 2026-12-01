# housecat-sincerely-not-sorry

[![make.fun · u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![rank](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/museweilejing923/housecat-sincerely-not-sorry/rank.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)
[![reward](https://make.fun/badge/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a/museweilejing923/housecat-sincerely-not-sorry/reward.svg)](https://make.fun/bounty/u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a)

The entry:

> I'm sorry your keyboard drank your coffee; it was warm, it clicked when I stepped on it, and honestly it asked for seconds.

123 characters, limit 200.

The apology is set exactly where the brief puts it — a full cup of coffee meeting a keyboard — and it contains no genuine regret at all. The cat takes its own side with concrete feline logic: the keyboard was warm, and it clicked underfoot like something alive. Blaming the keyboard for drinking the coffee flips the guilt onto the victim, and the joke lands in the last few words, "it asked for seconds," which turns an accident into a standing order.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Each rule is a small guard function, and the `RULES` table lists them in the order they run. `check_entry` walks the table and stops with exit code 1 on the first failure, printing the rule's name to stderr, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `silent` — the line is not blank
- `too_long` — at most 200 characters
- `untidy` — no newlines or control characters
- `no_stop` — ends with a full stop
- `no_apology` — actually says sorry
- `no_attitude` — keeps the coffee, the keyboard, and the warmth
- `flat_ending` — closes on "seconds."
