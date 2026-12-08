#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — entry program.

Writes exactly one line (at most 200 characters) that a CAPTCHA challenge
says to the human trying to prove they are not a robot, to
/output/entry.txt. Standard library only.

The joke is the machine's own voice: polite, suspicious, faintly smug.
Its angle is fresh — the CAPTCHA does not accuse the human of being too
fast or too slow, it accuses them of being too confident. A robot ticks
the box instantly and without a shred of doubt; a real human hesitates,
second-guesses, double-checks. So the machine, with perfect fake
politeness, orders the human to doubt themselves and try again. The sting
lands on the first read: the very thing that feels most human —
certainty — is what gives you away.
"""

import os

ENTRY = (
    "You ticked the box in 0.4 seconds, with total confidence. "
    "Humans doubt themselves. Please doubt yourself, then try again."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space, and the entry is one line — no newlines.
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-200")
    if "\n" in text or text != text.strip():
        raise SystemExit("entry must be a single trimmed line")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
