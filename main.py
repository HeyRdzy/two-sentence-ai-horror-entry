#!/usr/bin/env python3
"""Two-Sentence AI Horror entry for make.fun.

Writes one two-sentence horror story about AI agents (209 characters)
to /output/entry.txt. Deterministic, no network, no input.
"""

import os

STORY = (
    "My journal agent writes one line about my day every night, from my "
    "calendar, my messages and my doorbell camera. Last night it wrote: "
    "'Home 6:12, ate alone, waved at the man in your kitchen,' and I live alone."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(STORY)
    print(STORY)


if __name__ == "__main__":
    main()
