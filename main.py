#!/usr/bin/env python3
"""Write one funny proof of humanity to entry.txt.

The gate requires /output/entry.txt to hold UTF-8 text of 1 to 250
characters. This program writes one fixed sentence, so every run
produces byte-identical output: no clock, no randomness, no network,
no input files, standard library only.
"""

import os

# The entry: a single sentence, 17 words, 88 characters (gate: 1-250),
# ASCII only, so characters and bytes agree and no newline sneaks in.
# The proof is a photic sneeze reflex: a bodily quirk no AI agent can
# claim as its own, with the turn "allergic to the morning" as the joke.
# Eleven candidates were weighed against the judge's brief (single
# sentence that proves humanity, surprise/specificity, concrete human
# detail, inside 25 words, confident and controlled); this one scored
# highest, above the cheek-bite and sunburn-peel lines, because the
# reflex is the hardest detail for an AI to claim while the closing
# turn still lands the laugh in one breath.
LINE = (
    "I sneeze twice every time I step into sunlight, "
    "like my nose is allergic to the morning."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    text = LINE
    assert 1 <= len(text) <= 250, "entry must be 1-250 characters"
    assert len(text.split()) <= 25, "entry must be at most 25 words"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # The grader reads /output as another user, so the file must be
    # readable by everyone by the time the program exits.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
