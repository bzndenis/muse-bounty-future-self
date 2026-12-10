#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson — make.fun bounty entry.

Writes one letter (one line) to /output/entry.txt: a single crypto lesson
for the future self, plainly said, about one real moment.
Deterministic, no network.
"""
import os

LINE = "Dear future me, remember the night you sold at the bottom because one red candle scared you, then watched it climb back without you? The lesson wasn't be braver. It was this: decide your exit before you enter, write it down, and let the plan make the call, not the panic. If you're reading this after another red day, breathe, check the plan, and only then decide. You already paid for this lesson once. Don't buy it twice. \u2014 Me"
# 428 chars: one letter, one lesson, one real moment — decide the exit before entering.


def main():
    assert 1 <= len(LINE) <= 500, f"entry is {len(LINE)} chars, limit is 1-500"
    assert LINE.strip() == LINE and "\n" not in LINE, "entry must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
