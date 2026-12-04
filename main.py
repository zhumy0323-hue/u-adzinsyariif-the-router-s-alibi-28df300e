"""The Router's Alibi.

Writes one funny line, spoken in the voice of a WiFi router
explaining why it dropped the connection at exactly the wrong
moment. The program writes the entry text to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    # The router's voice: flimsy excuse, household turf war, panic.
    "I didn't drop you \u2014 your microwave called dibs on my "
    "channel, the neighbour's router started a turf war, and "
    "I panicked."
)


def main() -> Path:
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        # Local runs without a writable /output fall back to ./output.
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    return target


if __name__ == "__main__":
    main()
