# Lock the Character, Lock the Look

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/khaliefk/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/khaliefk/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A program that writes one reusable AI video formula (997 characters) for a
45-second animated short. The formula locks an original character, Pip, with
verbatim identity anchors and a reference sheet, gives a copy-paste shot
prompt with a negative prompt, fixes seed, character-reference and
LoRA/adapter strengths, freezes wardrobe, props and set, records all dialogue
first from one locked voice profile for lip-sync, and ends with QC thresholds,
finish settings and fixes for voice or background drift.

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976).

## How it works

`main.py` holds the formula as one fixed string and writes it unchanged on
every run, so the entry text is identical each time it is graded. The
formula itself does the locking: paste the anchor block into every shot
prompt, feed the master reference and the previous shot's end frame, keep
one seed base and one voice profile, and reject any shot that drifts on
face, hair, clip, outfit, hands or colour.

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (UTF-8, 997 characters, within
the 1 to 1000 character gate).

## Files

- `main.py` - writes the formula to `/output/entry.txt`
- `README.md` - this file
- `LICENSE` - MIT license

## License

MIT licensed; see `LICENSE`.
