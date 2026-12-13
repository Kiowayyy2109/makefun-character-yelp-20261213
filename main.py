#!/usr/bin/env python3
"""Write one Yelp-style review line to /output/entry.txt.

The reviewer is a bakery shopkeeper NPC rating the player who controls
the hero: he dumps hundreds of rusty swords looted from her own
cellar back onto her counter, buys
nothing, and hoards 99 elixirs for a final boss who is never coming
for bread. Standard library only; no network, no input.
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 He sells me 300 rusty swords from my own cellar, buys nothing, "
    "and hoards 99 elixirs 'for the final boss.' Sir, this is a bakery. "
    "The boss is not coming for bread. Would not trade again."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
