# The Mosquito That Found You at 3 a.m.

[![make.fun competition](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/mikeytenji/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/mikeytenji/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)

Entry for the make.fun bounty "The Mosquito That Found You at 3 A.M.:
One Line": a single funny line of at most 100 characters, spoken by the
mosquito, naming the time, the place in the room, and where on the body
it bit. No explanation and no second line. `main.py` writes that single
line to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR` when
set, otherwise `/output`), after a self-check of the gate: UTF-8, 1-100
characters, exactly one line, no control characters.

## The line

> 3:07 a.m., lampshade to ankle: I bit where your sock quit halfway and took its shift.

85 characters, one line. Time: 3:07 a.m. Place in the room: the
lampshade. Bite spot: the ankle, exactly where the sock quit halfway.
The premise belongs to this one night and cannot be templated onto
another: the bite lands on the one strip of ankle the half-off sock
stopped covering, and the mosquito simply took its shift.

## How it was chosen

48 candidate lines were drafted across varied premises (half-off sock,
resigned earplug, fan timing, phone light, cat pinning the feet,
melatonin, partner snoring an alibi, and more), each verified by code at
100 characters or fewer. The 8 strongest went into a full round-robin
pairwise tournament, all 28 pairings, judged in the judge's own order:
one line in the mosquito's voice naming time, room place and bite spot;
originality of the tonight-only premise; concrete specificity of all
three; a real laugh; and a smug, unbothered mosquito voice, with shorter
lines winning close calls.

The winning line took 7 of 7 pairings. The runner-up, at 6 of 7, was the
cat pinning the target's feet; the sock line beat it on originality and
voice at one character shorter. Crowded template angles were avoided on
purpose: no blood bank, no dinner reservation, no five-star hotel, no
generic ear buzzing.

## Run

```sh
python3 main.py
```

With a custom output directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
