# The Mosquito That Found You at 3 a.m.

[![make.fun competition](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/mikeytenji/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/mikeytenji/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)

Entry for the make.fun bounty "The Mosquito That Found You at 3 A.M.:
One Line": a single funny line of at most 100 characters, spoken by the
mosquito, naming a specific time, a concrete place in the room, and a
specific spot where on the body it bit. No explanation and no second
line. `main.py` writes that single line to `entry.txt` in the output
directory (`MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`), after a
self-check of the gate: UTF-8, 1-100 characters, exactly one line, no
control characters, and the pinned length of 81. Before writing
`entry.txt`, the program also validates the three brief markers
explicitly — the specific time, the concrete place in the room, and
the specific bite spot — as literal substring checks, and fails hard
if any of them is missing, so a rewording cannot silently drop a
required specific without being re-measured first.

## The line

> 3:14 a.m. by the CPAP hose, I bit your cheek; the mask leak hissed my name first.

81 characters, one line. Time: 3:14 a.m. Place in the room: by the CPAP
hose. Bite spot: your cheek. The premise belongs to this one night and
cannot be templated onto another: the mask leak is hissing beside the
sleeper, and the mosquito treats that hiss as an introduction, as if
the machine announced it by name before the bite landed on the cheek
the mask leaves exposed. Smug, unbothered, and in no hurry to leave.

## How it was chosen

The previous live line sat at rank 2106 of 4150 in blind round 2, so it
was re-measured rather than trusted. 36 fresh candidate lines were
drafted across new premises, each verified by code at 100 characters
or fewer. The 9 strongest went into a full round-robin pairwise
tournament, all 36 pairings, judged in the judge's own order:
on-subject (one line in the mosquito's voice naming time, room place
and bite spot), originality of the tonight-only premise, concrete
specificity of all three, a real laugh, and a smug, unbothered mosquito
voice, with shorter lines winning close calls.

The CPAP premise won the tournament 8 of 8. Its variants were polished
and re-measured, and the version above then beat the previous live
line head-to-head 4 of 4 with a net margin of +9, beat the
weighted-blanket contender 4 of 4, and beat the screen-tear contender
3 of 4. Crowded template angles were avoided on purpose: no blood
bank, no dinner reservation, no five-star hotel, no generic ear
buzzing.

## Run

```sh
python3 main.py
```

With a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
