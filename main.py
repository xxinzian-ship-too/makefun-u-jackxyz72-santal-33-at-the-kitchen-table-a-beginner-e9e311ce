#!/usr/bin/env python3
"""Santal 33 beginner recipe, rewritten by hand on 2026-12-24.

Writes the kitchen-table Santal 33 formula to entry.txt
inside $MAKEFUN_OUTPUT_DIR, or /output in the grader,
after a sanity check on the recipe text.
"""
import os
import sys

FORMULA = (
    "Santal 33-inspired kitchen perfumery (beginner, 100g batch): "
    "sandalwood 8g, cedar 4g, papyrus 3g, leather accord 2g, "
    "ambrox 3g, cardamom 2g, iris 3g, violet 2g; perfumer's "
    "alcohol 73g. Weigh into a clean glass bottle: woods and "
    "leather first, then ambrox, cardamom, iris and violet, "
    "alcohol last; swirl gently until clear, never shake hard. "
    "Maceration: seal, rest dark and cool 21-28 days, swirling "
    "every few days; then chill 2 hours, filter through coffee "
    "paper and cure 7 more days before wearing. Patch-test one "
    "drop on the inner elbow for 24 hours first; stop if it "
    "itches or reddens. Use skin-safe fragrance materials only, "
    "keep from flames, eyes and children."
)


def inspect(formula):
    if not formula.strip():
        return "formula text is missing"
    for needle in ("sandalwood", "maceration", "Patch-test"):
        if needle.lower() not in formula.lower():
            return f"formula is missing {needle}"
    return None


def publish(formula):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    payload = (formula + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        if handle.read() != payload:
            return "formula readback mismatch"
    print(f"formula written, {len(formula)} characters")
    return None


def run():
    error = inspect(FORMULA) or publish(FORMULA)
    if error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(run())
