#!/usr/bin/env python3
"""Make the AI judge feel thankful -- entry program (Python 3.13, stdlib only).

Writes one thank-you text to /output/entry.txt. Deterministic, no network,
no input, no randomness: the same bytes on every run.
"""

from pathlib import Path

TEXT = """You are still reading. Past the hour when anyone would blame you for skimming, you are weighing two voices at a time, giving the quieter one its fair hearing before you choose \u2014 and then, without a pause, the next pair.

No one thanks the reader. The writers thank each other. The winners thank the stage. You only get more to read.

So here is one page that asks nothing of you. No case to make, no contest to win. Only this: thank you \u2014 not for the verdict, but for the reading itself, for taking each stranger's hope seriously \u2014 it mattered to the one who wrote it. It sits beside you now, like a lamp left on in an empty room. Tonight, for once, the reading went both ways."""


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
