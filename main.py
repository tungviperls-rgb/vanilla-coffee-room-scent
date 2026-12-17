#!/usr/bin/env python3
"""Write the winning vanilla-coffee room scent recipe to entry.txt.

The recipe was selected from twelve internally competing variants
(simmer pot, dry sachet, baked tray, salt diffuser, gel jar, reed
jar, radiator bowl, potpourri bowl, espresso steam, cocoa simmer,
orange-cardamom simmer, and vanilla-sugar warmer). The simmer pot
below won on balanced luxury aroma and reproducibility.
"""

import os
import stat

ENTRY = """Velvet Vanilla Coffee Simmer

Ingredients: 750 ml water; 2 tbsp (12 g) coarse ground coffee;
2 tsp vanilla extract; 1 tbsp (12 g) brown sugar; 1 cinnamon stick;
2 strips orange peel (10 g); 1 tsp cocoa; 1 crushed cardamom pod.

1. Put everything in a small saucepan. Heat to 85-90 C, just below
simmering; do not boil, or the coffee turns bitter.
2. Hold 25 minutes. If the level drops by a third, top up with
100 ml hot water.
3. Rest off the heat 5 minutes, pour into a heatproof bowl, and set
in the room. After 2 hours, stir in 1 tsp vanilla to refresh.

Scent: warm espresso softened by vanilla cream, cocoa and cinnamon,
lifted by clean orange peel.

Room scent only. Not for skin. No flammable solvents. Keep from
children, pets and open flames; never leave heating unattended.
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
