#!/usr/bin/env python3
"""Call the Bitcoin Number: write one price call to /output/entry.txt.

Live BTC at build time (6 Dec 2026 ~07:50 WIB): about $43,185, after a
Thursday spot-ETF outflow of more than seven hundred million dollars and
a crash that took price from the mid-fifty-thousands to the low
forty-thousands inside two days. Target moment: 00:00 UTC on 8 Dec 2026.
"""

import os

ENTRY = "$41,900, because Thursday's spot ETFs lost more than seven hundred million dollars in one session and the outflow drove price down to the low forty-thousands the next day, so every bounce meets fresh institutional supply until that selling exhausts itself."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (path, len(ENTRY)))


if __name__ == "__main__":
    main()
