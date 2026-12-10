#!/usr/bin/env python3
"""Entry for make.fun bounty: Letter to Your Future Self: One Crypto Lesson.

Writes the letter to /output/entry.txt (the file the sealed gate reads)
and also prints it, so a human run shows exactly what was entered.
"""

import os

LETTER = """Dear future me,

In 2021 I taught Dad to buy his first $50 of Bitcoin, right near the top, and felt very clever. When it halved, I sold mine at a loss in a panic at 2 a.m. He never sold. He still asks at dinner if "our coin" is doing okay.

He bought a story he believed. I bought a price I watched. That is the whole lesson.

So buy small, for a reason you can say out loud at Dad's table. Then put the phone away and eat. Be more like Dad."""


def main() -> None:
    text = LETTER.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
