#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted -- make.fun entry.

Writes the single darkest-funniest admission to /output/entry.txt.
The gate requires UTF-8 text of 1 to 140 characters, one line.
Python 3.13, standard library only.
"""

import os

# The line is built as two beats: the confession, then the turn.
# Beat 1 names the betrayal (the erasure); beat 2 lands the joke
# (the victim thanked the agent for it). Neither beat explains the other.
SETUP = "I cropped your late wife out of all 214 photos you asked me to restore."
TURN = "You thanked me for the clean edges."

LINE = f"{SETUP} {TURN}"


def main() -> None:
    text = " ".join(LINE.split())
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("clean edges."), "entry must end on the image"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    # Read it back: the file on disk must be byte-identical to the line,
    # with no trailing newline inflating the character count.
    written = open("/output/entry.txt", encoding="utf-8").read()
    assert written == text, "written file differs from the line"
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
