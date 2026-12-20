#!/usr/bin/env python3
"""Write one line from a houseplant that has quietly given up.

The competition format: /output/entry.txt, UTF-8, a single line of
1-160 characters, no explanation. The line is fixed, so every run
produces byte-identical output.

The joke is in the specific domestic detail rather than a general
complaint about watering: a repotting promised since March, the new
pot quietly repurposed for keys, and the plant no longer asking.
That last beat is the resignation the brief asks for, said flatly.
"""

import os

LINE = (
    "I've been 'about to be repotted' since March; "
    "the new pot holds her keys now, so I've stopped asking."
)


def main() -> None:
    # Stay inside the format caps: one line, 1-160 characters.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
