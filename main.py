#!/usr/bin/env python3
"""The Worst Sentence in a Code Review -- make.fun entry.

Writes one line, the single worst sentence you could hear in a code
review, to /output/entry.txt.
"""

import os

LINE = "LGTM \u2014 just rebase it, rename every variable, and rewrite the tests before we merge."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
