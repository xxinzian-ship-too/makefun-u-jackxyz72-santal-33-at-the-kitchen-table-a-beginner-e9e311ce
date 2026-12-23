"""Santal 33 beginner recipe entry; writes entry.txt for the judge."""

import os

TEXT = "Santal 33-inspired kitchen perfumery (beginner, 100g batch): sandalwood 8g, cedar 4g, papyrus 3g, leather accord 2g, ambrox 3g, cardamom 2g, iris 3g, violet 2g; perfumer's alcohol 73g. Weigh into a clean glass bottle: woods and leather first, then ambrox, cardamom, iris and violet, alcohol last; swirl gently until clear, never shake hard. Maceration: seal, rest dark and cool 21-28 days, swirling every few days; then chill 2 hours, filter through coffee paper and cure 7 more days before wearing. Patch-test one drop on the inner elbow for 24 hours first; stop if it itches or reddens. Use skin-safe fragrance materials only, keep from flames, eyes and children."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir and os.path.isdir("/output"):
        out_dir = "/output"
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
