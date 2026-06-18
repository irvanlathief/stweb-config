#!/usr/bin/env python3
"""Mechanical AI-tell scanner used by the humanizer skill.

Usage: python3 scan.py path/to/draft.html
Prints line-numbered hits for em/en dashes, curly quotes, emoji, and a
slop-phrase list. Exits 0 if clean, 1 if anything was flagged.
"""
import re
import sys

SLOP_PHRASES = [
    "in today's fast-paced world",
    "in the realm of",
    "navigate the complexities of",
    "let's dive in",
    "it's important to note that",
    "in conclusion",
    "delve",
    "tapestry",
    "game-changer",
    "unlock the power of",
    "elevate your",
    "seamless",
    "robust solution",
    "leverage",
    "boasts",
    "stands as a testament to",
    "at the end of the day",
    "when it comes to",
]

EMOJI_PATTERN = re.compile(
    "["
    "\U0001F300-\U0001FAFF"
    "\U00002600-\U000027BF"
    "\U0001F1E6-\U0001F1FF"
    "]"
)


def scan(path: str) -> bool:
    clean = True
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()

    for i, line in enumerate(lines, start=1):
        if "—" in line or "–" in line:
            print(f"{i}: em/en dash -> {line.strip()}")
            clean = False
        if re.search("[‘’“”]", line):
            print(f"{i}: curly quote -> {line.strip()}")
            clean = False
        if EMOJI_PATTERN.search(line):
            print(f"{i}: emoji -> {line.strip()}")
            clean = False
        lowered = line.lower()
        for phrase in SLOP_PHRASES:
            if phrase in lowered:
                print(f"{i}: slop phrase '{phrase}' -> {line.strip()}")
                clean = False

    if clean:
        print("clean: no dashes, curly quotes, emoji, or slop phrases found")
    return clean


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: scan.py path/to/draft.html")
        sys.exit(2)
    ok = scan(sys.argv[1])
    sys.exit(0 if ok else 1)
