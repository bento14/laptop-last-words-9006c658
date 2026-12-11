#!/usr/bin/env python3
"""The funniest one-line thing a laptop says before dying.

Drafted ~25 candidates, then a 5-pass edit (structure, cuts, clarity,
voice, power). Criteria order: (1) truly last words of a dying laptop,
(2) funny on first read, (3) distinct sarcastic voice, (4) short/sharp.
The winner pairs the 1% battery everyone knows with the owner's
failure to plug in, landing the punchline on the final word.
"""
import os

# Second pass: "1%" reads instantly and mirrors the dying-battery
# warning itself; "just hit zero" lands harder than "reached zero".
LINE = "1% battery left, and my trust in you just hit zero."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
