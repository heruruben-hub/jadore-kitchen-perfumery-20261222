"""Golden Hour in a 10ml Bottle — an original J'adore-inspired kitchen perfume recipe.

Writes the recipe text to entry.txt in the output directory.
"""

import os

ENTRY = (
    "Golden Hour — a 10ml J'adore-inspired kitchen perfume (original blend, not "
    "Dior's formula). Use fragrance/essential oils, a clean pipette per oil, and a "
    "10ml roller bottle. "
    "Base: musk 6 drops, vanilla 4, cedar 3, blackberry 2. "
    "Heart: jasmine 6 drops, lily-of-the-valley 4, tuberose 3, freesia 3, rose 3, "
    "orchid 2, plum 2, violet 2. "
    "Top: pear 4 drops, melon 3, magnolia 3, peach 3, mandarin 3, bergamot 2. "
    "Order matters: add base first and swirl gently; add heart next and swirl again "
    "so florals bloom over the warm base; finish with top. Top up with about 8ml "
    "perfumer's alcohol (or jojoba for a softer oil), cap and shake. "
    "Macerate 10-14 days in a dark cupboard, shaking daily; the citrus-fruit sparkle "
    "settles into creamy white flowers over soft musk. Patch-test one drop on your "
    "inner elbow and wait 24 hours before wearing; skip it if it stings or reddens."
)

REQUIRED_NOTES = (
    # base
    "musk", "vanilla", "cedar", "blackberry",
    # heart
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet",
    # top
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
)


def main():
    """Write ENTRY to entry.txt under the configured output directory."""
    assert 1 <= len(ENTRY) <= 900
    assert ENTRY.strip()
    lowered = ENTRY.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    assert not missing, f"missing notes: {missing}"
    # Layers must be listed and added in base -> heart -> top order.
    assert lowered.index("base:") < lowered.index("heart:") < lowered.index("top:")
    assert "add base first" in lowered
    assert "add heart next" in lowered
    assert "finish with top" in lowered
    assert "macerate 10-14 days" in lowered
    assert "patch-test" in lowered and "24 hours" in lowered
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
