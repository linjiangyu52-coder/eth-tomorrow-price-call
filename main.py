"""ETH price call for tomorrow (make.fun entry).

Writes a single clear forecast to /output/entry.txt after validating it:
UTF-8 encodable, 1-600 characters, not whitespace-only, and it must
contain the target range and the invalidation level.
"""

import os

FORECAST = (
    "ETH tomorrow: relief bounce to $1,380-$1,450. "
    "The $1,614->$1,281 flush was a liquidation cascade that wiped longs "
    "and reset funding and open interest, so the marginal seller is exhausted. "
    "Spot buyers defended the $1,280-$1,300 shelf, which held. "
    "Thin weekend books plus short-covering should amplify the snapback. "
    "Invalidation: a daily close below $1,280 breaks the shelf and opens $1,200."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 600
REQUIRED_MARKERS = ("$1,380-$1,450", "$1,280")


def validate(text):
    text.encode("utf-8")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"forecast must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("forecast must not be whitespace-only")
    for marker in REQUIRED_MARKERS:
        if marker not in text:
            raise ValueError(f"forecast missing required marker: {marker}")
    return True


def main():
    validate(FORECAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORECAST + "\n")
    print(f"wrote {OUTPUT_PATH} ({len(FORECAST)} chars)")


if __name__ == "__main__":
    main()
