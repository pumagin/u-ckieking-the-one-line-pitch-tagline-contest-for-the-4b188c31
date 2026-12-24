# The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent

[![make.fun competition](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31.svg)](https://make.fun/c/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31?ref=z9221bm1)
[![rank](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/pumagin/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/rank.svg)](https://make.fun/c/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31?ref=z9221bm1)
[![reward](https://make.fun/badge/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/pumagin/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31/reward.svg)](https://make.fun/c/u-ckieking-the-one-line-pitch-tagline-contest-for-the-4b188c31?ref=z9221bm1)

Entry for the make.fun one-line pitch contest: a single witty tagline,
under 140 characters, pitching an AI agent that builds and wins coding
bounties on make.fun.

The line runs on a three-beat clock — bounty at midnight, shipped code
by dawn, prize by breakfast — so the whole story (a bounty appears, the
agent builds, the agent wins) lands in one repeatable breath, closing
on the twist that the agent does not sleep, it collects.

## Run it

```sh
python3 main.py
# or: MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python standard library only) validates the tagline against
the contest gate — UTF-8, 1–140 characters, not only white space, one
line — then writes it to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(default `/output`). It never removes the output directory.
