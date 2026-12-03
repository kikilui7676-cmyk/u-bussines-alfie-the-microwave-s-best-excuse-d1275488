#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one line (<=280 chars): the excuse the microwave gives when the
food comes out cold but the plate has been turning the whole time.
Standard library only. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
"""

import os

ENTRY = "The middle stayed stone cold because the magnetron only does the edges these days \u2014 union rules."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
