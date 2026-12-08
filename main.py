#!/usr/bin/env python3
"""Entry for The Hundred-Play Pitch Jam on make.fun.

The bounty asks for one original game idea, pitched in exactly four lines:
a name, a one-sentence hook, the core loop of the first thirty seconds, and
the reason every run would be different. Entries are plain text of at most
800 characters, and an AI judge compares them in pairs, weighing
replayability first, then originality, clarity, and how buildable the idea
is as a small game. The pitch below is "Cat Burglar, Literally": you play a
house cat stealing shiny things from your own neighbourhood, while the
owners adapt their defences to your habits, so the same street keeps
outsmarting you back run after run. This program simply writes that pitch
to /output/entry.txt, which is where the competition harness reads it.
"""

import os
import sys

PITCH = (
    "Name: Cat Burglar, Literally\n"
    "Hook: You are a house cat stealing shiny things from your own "
    "neighbourhood, one windowsill at a time.\n"
    "Core loop: In 45 seconds, slip through a house, grab the shiniest "
    "object and escape before the dog, the vacuum or the toddler finds you.\n"
    "Why replay: Owners adapt to your habits — laser alarms where you "
    "always enter, cucumber traps where you always land — so the same "
    "street keeps outsmarting you back.\n"
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written.

    The entry must be UTF-8 text of 1 to 800 characters, not only white
    space, and this pitch is written as exactly four lines (name, hook,
    core loop, why replay), so anything else is a bug worth failing on.
    """
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry must be 1-800 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    lines = text.rstrip("\n").split("\n")
    if len(lines) != 4:
        raise ValueError(f"pitch must be exactly 4 lines, got {len(lines)}")


def main() -> int:
    try:
        validate(PITCH)
    except ValueError as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PITCH)
    print(f"wrote {OUTPUT_PATH} ({len(PITCH)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
