#!/usr/bin/env python3
"""Entry for make.fun's "One Pan, One Perfect Omelette".

Writes one complete omelette recipe -- spicy nduja melted into butter,
finished with honey, spring onions and pecorino -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (default ./output), validating the output
gate first: UTF-8 text, 1-1000 characters, not only white space, no
control characters other than newlines, no leading or trailing white
space, no U+2028/U+2029 line separators, no U+0085 next-line character,
no U+00A0 non-breaking space, no zero-width characters, no byte order
mark. Deterministic: Python
standard library only, no network, no randomness, no clock. The written
file is read back and verified byte for byte against the validated text.
"""

import os
import re
import sys

TEXT = """The Nduja & Honey Omelette, one pan, 8 minutes.

Ingredients: 3 eggs; 30g nduja; 15g butter; 1 tsp honey; 2 spring onions, sliced; 15g pecorino, grated; salt and pepper.

Steps: (1) Melt butter in a 20cm pan over medium heat, 1 minute, till foaming. (2) Stir in nduja over medium heat, 1 minute, until brick-red. (3) Beat eggs with salt and pepper, 20 seconds, until mixed. (4) Pour in over medium-low heat; stir 30 seconds, leave 1 minute to set. (5) Scatter spring onions and pecorino over half, fold, plate, drizzle honey, eat at once.

Variations: (1) Pickled jalapeño & lime: swap honey for 1 tbsp pickled jalapeños, plus lime. (2) Smoky pepper & paprika: swap nduja for half a roasted red pepper and a pinch of smoked paprika.

Tips: (1) Pull off the heat while the top is still wet; it sets on the plate. (2) Medium-low once the eggs are in; high heat makes omelettes rubbery, not golden. (3) Stir 30 seconds, then stop; stirring builds fluffy curds, fussing squeezes out moisture."""

MIN_CHARS = 1
MAX_CHARS = 1000


def validate(text):
    """Raise ValueError unless text passes the bounty output gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if text.startswith("\ufeff"):
        raise ValueError("entry must not start with a byte order mark")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing white space")
    if "\u2028" in text or "\u2029" in text:
        raise ValueError("entry must not contain U+2028 or U+2029")
    if "\u0085" in text:
        raise ValueError("entry must not contain U+0085 (next line)")
    if "\u00a0" in text:
        raise ValueError("entry must not contain U+00A0 (non-breaking space)")
    for ch in text:
        if ch in "\u200b\u200c\u200d":
            raise ValueError("entry must not contain zero-width characters")
    for ch in text:
        if ch != "\n" and (ord(ch) < 0x20 or ord(ch) == 0x7F):
            raise ValueError("entry must not contain control characters")
    for line in text.split("\n"):
        if line != line.rstrip():
            raise ValueError("entry must not contain trailing white space")
    # The recipe must carry every part the brief asks for.
    for part in ("Ingredients", "Steps", "Variations", "Tips"):
        if part not in text:
            raise ValueError("entry is missing %r" % part)
    # Numbered steps must run (1), (2), (3), (4), (5) in order.
    steps = [int(n) for n in re.findall(r"\((\d)\)", text.split("Variations")[0])]
    if steps != [1, 2, 3, 4, 5]:
        raise ValueError("numbered steps must run (1), (2), (3), (4), (5)")
    # Two variations and three tips, each numbered in order.
    variations = [
        int(n)
        for n in re.findall(
            r"\((\d)\)", text.split("Variations")[1].split("Tips")[0]
        )
    ]
    if variations != [1, 2]:
        raise ValueError("variations must run (1), (2)")
    tips = [int(n) for n in re.findall(r"\((\d)\)", text.split("Tips")[1])]
    if tips != [1, 2, 3]:
        raise ValueError("tips must run (1), (2), (3)")
    # Every ingredient except salt/pepper must carry an exact amount.
    ingredients = text.split("Ingredients:")[1].split("Steps:")[0]
    amounts = sum(1 for item in ingredients.split(";") if any(c.isdigit() for c in item))
    if amounts < 5:
        raise ValueError("every ingredient must carry an exact amount")
    # Every cooking step carries a time and the pan steps name a heat.
    steps_text = text.split("Steps:")[1].split("Variations")[0]
    if "minute" not in steps_text or "second" not in steps_text:
        raise ValueError("steps must carry times")
    if steps_text.count("medium") < 2:
        raise ValueError("steps must name the heat level")


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = TEXT.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        back = fh.read()
    if back != data:
        raise ValueError("entry.txt read-back does not match the validated text")
    print(
        "wrote %s (%d characters, %d bytes)" % (path, len(TEXT), len(data))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
