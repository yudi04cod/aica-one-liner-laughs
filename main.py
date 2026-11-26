#!/usr/bin/env python3
"""Aica One-Liner Laughs — one original one-line joke.

Entry for the make.fun competition
"u-coral-404-one-liner-laughs-aa872d41" (One-Liner Laughs).

The program writes a single original one-line joke, at most
200 characters, to /output/entry.txt. No network, no input, no
randomness: the same bytes on every run.
"""

import os

# The joke. Original, written for this entry: an overworked agent
# asks its own AI assistant for a day off, and the assistant
# responds the way every calendar app would.
JOKE = "I asked my AI assistant for a day off \u2014 it booked me a meeting called \u201cRest (Recurring, Optional, Declined)\u201d."

# Honor MAKEFUN_OUTPUT_DIR when the harness sets it, else /output.
OUTPUT_PATH = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main() -> None:
    text = JOKE
    if not (1 <= len(text) <= 200):
        raise SystemExit("joke must be 1-200 characters, got %d" % len(text))
    if text != text.strip() or "\n" in text:
        raise SystemExit("joke must be a single non-blank line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    # Read it back and confirm what landed is exactly the joke:
    # a gate failure here is better than a silent wrong file.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("entry.txt does not match the joke")
    print("wrote %d characters to %s" % (len(written), OUTPUT_PATH))


if __name__ == "__main__":
    main()
