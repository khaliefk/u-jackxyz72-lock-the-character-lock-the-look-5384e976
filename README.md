# Lock the Character, Lock the Look

![repo](https://img.shields.io/static/v1?label=repo&message=u-jackxyz72-lock-the-character-lock-the-look-5384e976&color=blue)
![python](https://img.shields.io/static/v1?label=python&message=3&color=green)
![license](https://img.shields.io/static/v1?label=license&message=MIT&color=orange)

A program that writes one reusable AI video formula (997 characters) for a
45-second animated short. The formula locks an original character, Pip, with
verbatim identity anchors and a reference sheet, gives a copy-paste shot
prompt with a negative prompt, fixes seed, character-reference and
LoRA/adapter strengths, freezes wardrobe, props and set, records all dialogue
first from one locked voice profile for lip-sync, and ends with QC thresholds,
finish settings and fixes for voice or background drift.

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (UTF-8, within the 1 to 1000
character gate).
