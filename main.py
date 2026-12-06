#!/usr/bin/env python3
"""Hot Take — make.fun entry.

Writes exactly one hot-take line to /output/entry.txt: the most
controversial but true take on AI coding agents, stated as a single
sentence with no hedging.

Deterministic, no network calls, no input files. The line is a constant
in this file, so every run produces byte-identical output.
"""

import os

LINE = (
    "If your coding agent needs a 400-line prompt to write a 40-line "
    "function, you did not automate programming, you just moved the "
    "boilerplate into English."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The file itself (not /output) is made world-readable for the grader.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
