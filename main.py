"""Blue Hour, Kitchen Batch: write the perfume recipe entry text."""

from pathlib import Path

TEXT = "BLUE HOUR, KITCHEN BATCH - inspired-by, public notes only. Makes 50 g. Oils 9 g: top lemon 2.0 g, mint 0.5 g; heart grapefruit 1.6 g, ginger 0.9 g; base cedarwood 2.0 g, sandalwood 1.4 g, incense 0.6 g. Perfumer's alcohol 40.5 g, distilled water 0.5 g. Weigh oils into a clean amber bottle base-first (incense, cedarwood, sandalwood, ginger, grapefruit, mint, lemon) so the bright top notes go in last. Rest 24 h, add alcohol and water, cap and shake 2 min. Macerate 21 days in a dark cool cupboard, shake daily the first week, then weekly. Chill 4 h, coffee-filter into a spray bottle; if it bites, add 2 g alcohol and rest 3 more days. Safety: dab a little on your inner arm, wait 24 h before wider use; skip broken skin and sun on sprayed skin (citrus)."


def main() -> None:
    assert 1 <= len(TEXT) <= 800, "entry text must fit the 800-character gate"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
