[![make.fun · u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/thanhvu261090/makefun-u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/thanhvu261090/makefun-u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)

# Your Fridge's Funniest One-Line Complaint About You

A tiny stdlib-only Python program that writes exactly one line — the
fridge's funniest complaint about its owner — to `entry.txt` and prints it.

## Run

```bash
python3 -P -s main.py
```

The output directory is taken from `MAKEFUN_OUTPUT_DIR` (default `/output`)
and is created if needed. The program is deterministic: every run produces
byte-identical stdout and `entry.txt`. It asserts the entry is a single line
of 1–280 characters before writing, and needs no network or dependencies.

## Entry

> You label leftovers with the date like that helps, then on day nine you eat them anyway, whispering 'still good' straight into my light.

## Why this complaint

Everyone labels leftovers as if the date were a promise, then quietly
breaks it a week later. The fridge has watched the whole ritual -- the
careful dating, the day-nine surrender, the whispered "still good" --
and this one line is its entire review.

## License

MIT — see [LICENSE](LICENSE).
