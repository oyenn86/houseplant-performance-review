"""Write the houseplant performance-review one-liner for the make.fun entry.

Tiny and deterministic: one line to /output/entry.txt, creating the
output directory if needed. No network, no input, no secrets.
"""

import os

# One line, 1-200 characters: flat appraisal vocabulary
# (rating, strength) carrying specific plant-care evidence, closed
# by the replacement-plant twist.
LINE = (
    "Rating: 2/5 — waters me after Googling 'why yellow?', "
    "turns me to guests, not sunlight, and logged two weeks "
    "away as 'self-care' while I rehearsed dying; strength: "
    "apologising to my replacement."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
