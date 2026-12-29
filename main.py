#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to entry.txt.

The keys speak for themselves: one sentence, UTF-8, 1-200 characters,
written to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
"""
import os

ENTRY = (
    "We're sorry, but after six years of 6am jingling, couch-cushion "
    "exile, and blame for every late bus, we voted unanimously \u2014 even "
    "the mailbox key \u2014 to stay home and watch you knock politely for once."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        assert f.read() == data


if __name__ == "__main__":
    main()
