#!/usr/bin/env python3
"""Write the Luxury Vanilla Coffee Room Scent entry (v3) to entry.txt.

Winning mechanism (see variants.md): a wax-free, flame-free melt cup.
Refined coconut oil acts as a neutral carrier that rounds the coffee's
bitterness and carries the vanilla, warmed gently in a ramekin so the
scent diffuses steadily and can be re-warmed on later evenings.
"""

import os
import stat

ENTRY = """Vanilla Espresso Melt Cup (wax-free, flame-free)

Put in a small heatproof ramekin: 3 Tbsp refined coconut oil (neutral, no coconut smell), 2 tsp finely ground dark-roast coffee, 1 tsp Dutch cocoa, 1 tsp vanilla sugar, seeds from 1/2 vanilla pod (or 1/2 tsp vanilla bean paste), 1 lightly crushed green cardamom pod, and a pinch of salt.

Set the ramekin on an electric mug warmer on low, or in a bowl of hot (not boiling) water. Warm 20-30 minutes, stirring halfway, until liquid and glossy. Switch off and leave uncovered.

Scent: deep espresso softened by vanilla bean and dark cocoa, with a whisper of cardamom - like a quiet hotel lounge. Re-warm up to 3 evenings, then discard. Room scent only: do not eat or apply to skin. Keep away from children and pets."""


def main() -> None:
    text = ENTRY + "\n"
    encoded = text.encode("ascii")  # plain ASCII only; raises otherwise
    assert len(text) <= 790, f"char gate exceeded: {len(text)}"
    assert len(encoded) <= 790, f"byte gate exceeded: {len(encoded)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(encoded)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {path}: {len(text)} chars, {len(encoded)} bytes")


if __name__ == "__main__":
    main()
