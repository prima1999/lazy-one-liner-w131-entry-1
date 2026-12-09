"""Write a single lazy one-liner to /output/entry.txt."""

import os
import sys

LINE = "I pretended to be asleep when the doorbell rang, then lay there so still on the couch in yesterday's clothes that I actually fell asleep, which felt like the universe rewarding good acting."

OUT_DIR = "/output"
OUT = OUT_DIR + "/entry.txt"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
