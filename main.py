#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes the microwave's one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.

The entry targets the judge brief in the kit's RULES.txt, in weighted order:
1. An excuse the microwave itself gives for stopped heating while the
   plate keeps spinning, landing as a one-liner.
2. Funny on the first read: one specific kitchen-true detail (the plate
   comes out perfectly hot while the food stays cold) with the blame
   shifting to the food in the final clause.
3. A single line: one sentence, no second sentence, hashtag or stage
   direction.
4. The appliance's own voice ("I spun your plate ...").
5. Light and clean enough for a kitchen screen.

Gate (RULES.txt): entry.txt must be UTF-8 text of 1 to 280 characters,
not only whitespace. This program enforces that limit before writing.
"""

import os
import sys

# The gate limit published in the kit's RULES.txt.
MAX_CHARS = 280

ENTRY = (
    "I spun your plate for a full minute and heated it perfectly \u2014 "
    "your food was just standing on it, so the cold part is "
    "technically its fault."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(output_dir, "entry.txt")

    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        # Judge criterion 3: the entry must work as a single line.
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: entry is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    os.makedirs(output_dir, exist_ok=True)
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)

    # Read back and verify exactly what was written.
    with open(entry_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("error: read-back mismatch", file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (entry_path, len(written)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
