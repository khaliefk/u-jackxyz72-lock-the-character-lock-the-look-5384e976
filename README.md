# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/khaliefk/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/khaliefk/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976): Lock the Character, Lock the Look.

## Description

A program that writes one reusable AI video formula (999 characters) for a
short animated story. The formula builds a reference sheet for an original
character, Mio, with fixed face, hair, clip side, outfit, palette and
proportions, then gives a copy-paste shot prompt with a negative prompt.
Continuity is held by one model version, a seed per shot, character
reference and LoRA/adapter strengths, the master sheet plus the previous
end frame, and frozen wardrobe, prop hand, set and screen direction, with
three takes per shot and only on-model takes kept. Dialogue is recorded
first from one locked voice profile so lip-sync, room tone, music level and
action-cued effects stay steady, and the finish rejects drift before
denoise, deflicker, frame interpolation, upscale and export.

## How it works

`main.py` holds the formula as a fixed string, checks it against the
1 to 1000 character gate, and writes it unchanged on every run to
`/output/entry.txt` with mode 0644, falling back to `./output/entry.txt`
when `/output` is not writable.

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (UTF-8, 999 characters).

## Files

- `main.py` - writes the formula to `/output/entry.txt`
- `README.md` - this file
- `LICENSE` - MIT license

## License

MIT licensed; see `LICENSE`.
