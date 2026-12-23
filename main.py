"""Santal 33 recipe for beginners; entry.txt when an output dir is set."""

import os
from pathlib import Path

RECIPE = (
    "Santal 33-inspired kitchen perfumery (beginner, 100g batch): "
    "sandalwood 8g, cedar 4g, papyrus 3g, leather accord 2g, ambrox 3g, "
    "cardamom 2g, iris 3g, violet 2g; perfumer's alcohol 73g. "
    "Weigh into a clean glass bottle: woods and leather first, then ambrox, "
    "cardamom, iris and violet, alcohol last; swirl gently until clear, "
    "never shake hard. Maceration: seal, rest dark and cool 21-28 days, "
    "swirling every few days; then chill 2 hours, filter through coffee "
    "paper and cure 7 more days before wearing. Patch-test one drop on the "
    "inner elbow for 24 hours first; stop if it itches or reddens. "
    "Use skin-safe fragrance materials only, keep from flames, eyes and children."
)


def main() -> None:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(chosen) if chosen else Path("/output")
    if chosen or target.is_dir():
        target.mkdir(parents=True, exist_ok=True)
        (target / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    else:
        print(RECIPE)


if __name__ == "__main__":
    main()
