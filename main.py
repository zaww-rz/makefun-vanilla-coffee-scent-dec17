"""Luxury Vanilla Coffee Room Scent Recipe (make.fun entry, final)."""

import os

ENTRY = (
    "Velvet Caf\u00e9 Simmer: Add 600 ml water, 24 g lightly cracked whole "
    "coffee beans, 1 split vanilla pod (about 3 g, seeds scraped in), "
    "6 g dark brown sugar, 4 g cocoa nibs, 3 g fresh orange peel, and "
    "1 g fine sea salt to a small pan. Bring to a bare simmer, then keep "
    "on the lowest heat 45\u201360 minutes, topping up with 100 ml hot water "
    "if it falls below half; never leave unattended. It smells like warm "
    "vanilla cream folded into fresh espresso, with a soft caramel-orange "
    "glow\u2014neither note shouting. Room scent only: do not drink or apply "
    "to skin. Cool, strain, and discard the same day; make fresh each time."
)


def write_entry(target="/output/entry.txt"):
    """Write ENTRY plus a trailing newline, falling back to ./output."""
    try:
        os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        return target
    except OSError:
        fallback = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        return fallback


if __name__ == "__main__":
    print(write_entry())
