#!/usr/bin/env python3
"""Entry for make.fun bounty: Explain Your Job to Grandma in One Line.

A single plain-language sentence that both explains a modern job and makes
grandma smile. Written to /output/entry.txt for the house judge.
"""
import os

LINE = (
    "Grandma, I'm a data analyst - I teach a computer to count things so grown-ups "
    "can argue about the numbers with real confidence."
)


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
