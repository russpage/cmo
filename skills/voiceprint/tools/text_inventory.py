#!/usr/bin/env python3
"""Transparent text-only recording-script inventory. NOT a phoneme counter."""
import argparse
import re
from collections import Counter
from pathlib import Path

PROBES = ("th", "sh", "ch", "ng", "qu", "oo", "ee", "ou", "aw", "er", "ar", "or", "ai", "oi")
WORD_RE = re.compile(r"[A-Za-z]+(?:['’-][A-Za-z]+)*")


def inspect(text):
    words = [w.lower() for w in WORD_RE.findall(text)]
    return {
        "word_count": len(words),
        "unique_words": len(set(words)),
        "orthographic_probes": {probe: sum(probe in word for word in words) for probe in PROBES},
        "most_common": Counter(words).most_common(10),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path)
    args = parser.parse_args()
    stats = inspect(args.script.read_text(encoding="utf-8"))
    print("Words:", stats["word_count"])
    print("Unique words:", stats["unique_words"])
    print("Orthographic probes (NOT phoneme coverage):")
    for probe, count in stats["orthographic_probes"].items():
        print(f"  {probe}: {count}")
    print("Most common words:", stats["most_common"])


if __name__ == "__main__":
    main()
