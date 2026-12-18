#!/usr/bin/env python3
"""Write the winning vanilla-coffee room scent recipe (v2) to entry.txt.

Selected from twelve internally competing variants (see variants.md).
Unlike v1's water simmer pot, the winner uses dry heat: coarse salt
heated on a tray acts as a warmth reservoir and scent carrier, whole
coffee beans are dry-toasted and lightly crushed, and a split vanilla
pod plus vanilla sugar bloom first before the coffee follows. The
mixture can be refreshed the next day by reheating.
"""

import os
import stat

ENTRY = """Toasted Vanilla-Coffee Salt

Ingredients: 200 g coarse salt; 40 g whole coffee beans; 1 vanilla pod, split, scraped; 2 tsp vanilla sugar; 1 tsp cocoa; 1/2 tsp cinnamon; 2 strips orange peel.

1. Heat salt on a tray at 120 C, 15 minutes.
2. Toast beans, cocoa and cinnamon in a dry pan over medium heat, 3 minutes, shaking, until glossy. Crush beans lightly.
3. Tip hot salt into a wide ceramic bowl; fold in beans, vanilla seeds and pod, vanilla sugar and peel. Rest 10 minutes: vanilla blooms first, coffee follows.
4. Stir hourly. Next day, refresh: reheat 10 minutes at 120 C, add 1 tsp vanilla sugar.

Scent: toasted espresso, warm vanilla cream, cocoa, cinnamon, bright orange edge.

Room scent only, not for skin. No flammable solvents. Hot salt burns; keep from children/pets.
"""


def output_dir():
    """Return the directory entry.txt should be written to."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        try:
            os.makedirs("/output", exist_ok=True)
            return "/output"
        except OSError:
            pass
    return os.path.join(os.getcwd(), "output")


def main():
    text = ENTRY.strip() + "\n"
    assert text.isascii(), "entry must be plain ASCII"
    assert 1 <= len(text) <= 790, f"entry length {len(text)} out of gate"
    assert len(text.encode("utf-8")) <= 790, "entry byte length out of gate"

    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {path}: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
