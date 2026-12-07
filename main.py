#!/usr/bin/env python3
"""Paper Tide — a four-line game pitch for The Hundred-Play Pitch Jam.

Writes exactly four lines to /output/entry.txt:
Name, Hook, Core loop (first 30 seconds), Why replay.
Gate: UTF-8 text, 1-800 characters, not only whitespace.
"""

import os

ENTRY = """Paper Tide
You fold paper boats to carry the last letters of a flooded city, and every fold decides whether your boat sails home or sinks.
In the first thirty seconds you pick a sheet, crease it into one of three hulls — wide, narrow, or deep-keeled — and launch it into the current as the water starts rising.
Each run deals a new river — different currents, winds, papers and drowned streets — and every rescued letter unlocks a new fold, so no two crossings ever sail the same."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
