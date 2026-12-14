# Lock Nara, Every Shot

[![make.fun competition](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Gyokuen01/lock-look-nara-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Gyokuen01/lock-look-nara-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

A single-file, standard-library-only Python program for the
[Lock the Character, Lock the Look](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
competition on make.fun.

Running `python3 -P -s main.py` writes one reusable AI video formula
(under 1,000 characters) to `/output/entry.txt`. The formula locks an
original character, Nara, across scenes, shots, expressions and poses:
a reference sheet with verbatim identity anchors, a shot prompt
template with a negative prompt, seed/reference/LoRA continuity rules,
one fixed voice profile with lip-sync timing, and a finish pass with
upscale, interpolation, deflicker and export settings, plus a short
troubleshooting checklist with a reject rule.

No third-party packages and no sibling-module imports: the grader runs
the entrypoint with `python3 -P -s`, so everything lives in `main.py`.
