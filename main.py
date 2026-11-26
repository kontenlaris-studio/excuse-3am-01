#!/usr/bin/env python3
"""The 3 AM Excuse — make.fun one-liner entry.

A hardware wallet, in its own voice, refuses to sign a transaction at 3 AM.

The line works because it is the wallet speaking, not a human about a wallet:
its red blink is a language, its seed phrase lives somewhere absurd, and the
refusal lands in the final clause. The blink count (three) and the hour (3 AM)
are the same joke, told twice.
"""

import os

LINE = (
    "I blinked red three times, which in wallet means: it is 3 AM, "
    "your seed phrase is in a sock, and I am not signing this."
)


def main() -> None:
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
