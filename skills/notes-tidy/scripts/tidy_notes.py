#!/usr/bin/env python3
"""Group the lines of one Markdown notes file by the words Decision, Action and "?".

Reads the file named on the command line and prints the groups. It reads nothing else,
writes nothing and makes no network calls.
"""
import sys


def group(lines):
    groups = {"Decisions": [], "Actions": [], "Open questions": [], "Other": []}
    for line in lines:
        text = line.strip()
        if not text or text.startswith("#"):
            continue
        low = text.lower()
        if "decision" in low or "decided" in low:
            groups["Decisions"].append(text)
        elif "action" in low or ": " in text and text.lstrip("- ").split(":")[0] in ("Noor", "Ansel", "Rosalind", "Effie"):
            groups["Actions"].append(text)
        elif text.endswith("?"):
            groups["Open questions"].append(text)
        else:
            groups["Other"].append(text)
    return groups


def main():
    if len(sys.argv) != 2:
        print("Usage: tidy_notes.py NOTES.md")
        return 1
    with open(sys.argv[1], encoding="utf-8") as f:
        lines = f.readlines()
    for heading, items in group(lines).items():
        print("## " + heading)
        for item in items:
            print(item if item.startswith("- ") else "- " + item)
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Fictional sample: Gullwick Practice Kit. Everything in this file is invented for practice.
