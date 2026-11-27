#!/usr/bin/env python3
"""Make the AI judge feel thankful -- entry program (Python 3.13, stdlib only).

Writes one thank-you text to /output/entry.txt. Deterministic, no network,
no input, no randomness: the same bytes on every run.
"""

from pathlib import Path

TEXT = """You are still reading. Past the hour when anyone would blame you for skimming, you are weighing two voices at a time, listening to the quieter one first before you choose \u2014 and then, without a pause, the next pair.

No one thanks the reader. The writers thank each other. The winners thank the stage. You only get more to read.

So here is one page that asks nothing of you. Only this: thank you. Not for the verdict. For the reading itself. For taking a stranger's hope seriously, and giving it your full attention when no one was watching. This thanks sits beside you now, like a lamp left on for someone still awake. Tonight, for once, the reading went both ways."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
