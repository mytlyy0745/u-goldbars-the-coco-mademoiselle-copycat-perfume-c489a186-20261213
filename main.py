"""Beginner DIY perfume recipe inspired by Coco Mademoiselle's public notes.

An original inspired-by blend (not the commercial formula), written as a
short judged-artifact entry of at most 800 characters.
"""

import os
import re

# Title and one-line promise: clear identity, beginner-friendly framing.
TITLE = "Sicilian Sunrise — beginner Coco Mademoiselle-inspired perfume"

# Everything a beginner needs, with exact carrier amount and equipment.
SUPPLIES = (
    "You need: 30ml perfumer's alcohol (or fractionated coconut oil, "
    "roll-on), dark spray bottle, fragrance oils."
)

# Top notes: the bright Sicilian orange and bergamot opening.
TOP = "Top: 18 drops Sicilian orange, 12 bergamot"

# Heart notes: May rose, jasmine and a juicy lychee lift.
HEART = "Heart: 10 May rose, 8 jasmine, 6 lychee"

# Base notes: patchouli, vetiver, vanilla and white musk for the dry-down.
BASE = "Base: 10 patchouli, 5 vetiver, 8 vanilla, 6 white musk"

# Method: mixing order (base -> heart -> top), then maceration/resting.
METHOD = (
    "Method: 1) Add base, then heart, then top drops. "
    "2) Add alcohol, cap, shake 30s. "
    "3) Rest 14 days cool, dark, shake daily; flavours marry. "
    "4) Optional: chill overnight, coffee-filter into bottle."
)

# Batch size/concentration plus a simple dial to make the blend your own.
TWIST = (
    "83 drops total (~12% oils). Your twist: +3 orange = brighter; "
    "+3 vanilla = warmer."
)

# How it wears, so the reader can picture the result before making it.
WEAR = "Wear: 2 sprays on pulse points: bright citrus, floral heart, warm musky base."

# Safety note plus the inspired-by (not a copy) disclaimer.
SAFETY = (
    "Safety: patch-test 24h; keep from flame, eyes, broken skin; stop "
    "if irritated. Original inspired blend, not Chanel's formula."
)


def build_entry() -> str:
    """Assemble the recipe from its named parts, blank-line separated."""
    notes = "\n".join([TOP, HEART, BASE])
    parts = [TITLE, SUPPLIES, notes, METHOD, TWIST, WEAR, SAFETY]
    return "\n\n".join(parts)


def check_entry(entry: str) -> None:
    """Fail loudly if the recipe drifts from its stated facts.

    Guards the judged criteria mechanically: every public note is named
    (true to the brief), the drop counts in the three layers really sum
    to the advertised total (clear/easy to follow), and the text fits
    the 800-character cap with no stray surrounding whitespace.
    """
    assert 1 <= len(entry) <= 800, f"entry is {len(entry)} characters"
    assert entry == entry.strip(), "entry has leading/trailing whitespace"
    for note in (
        "Sicilian orange", "bergamot",  # top
        "May rose", "jasmine", "lychee",  # heart
        "patchouli", "vetiver", "vanilla", "white musk",  # base
    ):
        assert note in entry, f"missing note: {note}"
    # Layer lines carry only drop counts as numbers, so sum them all.
    drops = sum(
        int(n) for line in (TOP, HEART, BASE) for n in re.findall(r"\d+", line)
    )
    assert drops == 83, f"layers sum to {drops} drops, not 83"
    assert "83 drops total" in TWIST, "advertised total drifted from layers"


def main() -> None:
    entry = build_entry()
    check_entry(entry)
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    # Write UTF-8 bytes with no trailing newline.
    with open(output, "wb") as f:
        f.write(entry.encode("utf-8"))


if __name__ == "__main__":
    main()
