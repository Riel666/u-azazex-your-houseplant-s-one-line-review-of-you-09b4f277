#!/usr/bin/env python3
"""Write the entry to /output/entry.txt.

The entry is "Still Here Out of Spite": the one-line performance review a houseplant would write about its caretaker, in the plant's own voice. 147 characters, inside the
competition gate of 1-199 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """He waters me when he remembers, which is never, then holds me up to the window like sunlight is an apology. I am still here out of spite, not care."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
