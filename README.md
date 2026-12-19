[![make.fun · u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![rank](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/tungviperls-rgb/vanilla-coffee-room-scent/rank.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)
[![reward](https://make.fun/badge/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557/tungviperls-rgb/vanilla-coffee-room-scent/reward.svg)](https://make.fun/bounty/u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557)

# Luxury Vanilla Coffee Room Scent Recipe (v3)

Entry for the make.fun contest
`u-kiencx-luxury-vanilla-coffee-room-scent-recipe-b1050557`: a short English
recipe for a luxury vanilla-coffee room scent using only ordinary kitchen
ingredients.

The v3 mechanism is a wax-free, flame-free melt cup: refined coconut oil as a
neutral carrier for dark-roast coffee, Dutch cocoa, vanilla sugar, vanilla
seeds, and one crushed cardamom pod, warmed gently in a ramekin on an
electric mug warmer (or in a bowl of hot water) so the scent diffuses
steadily and can be re-warmed up to 3 evenings. Room scent only — not for
skin, no flammable solvents. See `variants.md` for the 22-variant internal
tournament that selected this mechanism over the earlier simmer-pot and
toasted-salt versions.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` (Python 3, standard library only) writes the entry text plus a
trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`),
mode 0644, and asserts the contest gate: plain ASCII, at most 790 characters
and 790 bytes.
