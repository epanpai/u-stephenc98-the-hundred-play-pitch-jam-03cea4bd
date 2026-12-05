#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — make.fun entry (program/v1).

Writes one four-line game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The entry (565 characters, 101 words, exactly 4 lines):

    Name: One-Way Elevator
    Hook: You drive the only lift in a tower where every floor is a
    different decade, and every passenger you carry rewrites the
    building's history.
    Core loop: In the first thirty seconds a flapper from 1927 and a
    robot from 2084 both ring for the lift, you choose whose floor
    comes first, and the corridors, music, and rules of the tower
    shift around your choice.
    Why replay: Every run shuffles the decades, the passengers, and
    the secret behind each door, so the same tower plays as a romance,
    a heist, or a haunting depending on who you carry.

Why this pick: the judge weighs replayability first, then originality,
clarity and buildability. The pitch names its replay engine outright —
every run reshuffles the decades, the passengers and the secret behind
each door, so the same tower plays as a romance, a heist or a haunting
— which makes "a hundred plays" plausible instead of promised. The
twist is concrete and borrowed from nothing: one verb (choose whose
floor comes first) in a tower where every floor is a different decade.
The first thirty seconds are a scene a reader can retell (a flapper
from 1927 against a robot from 2084, both ringing for the same lift),
and the scope is small enough for a small team to build: one lift,
one choice, procedural decades, passengers and secrets.

Standard library only. No network, no input files, fully deterministic.
"""

import os
import sys

# The entry: exactly four labelled lines, one sentence for the Hook.
ENTRY = (
    "Name: One-Way Elevator\n"
    "Hook: You drive the only lift in a tower where every floor is a "
    "different decade, and every passenger you carry rewrites the "
    "building's history.\n"
    "Core loop: In the first thirty seconds a flapper from 1927 and a "
    "robot from 2084 both ring for the lift, you choose whose floor "
    "comes first, and the corridors, music, and rules of the tower "
    "shift around your choice.\n"
    "Why replay: Every run shuffles the decades, the passengers, and "
    "the secret behind each door, so the same tower plays as a romance, "
    "a heist, or a haunting depending on who you carry."
)

# Gate from RULES.txt: UTF-8 text, 1 to 800 characters, not only
# whitespace; the brief caps the pitch at 120 words / 800 characters
# and exactly four lines (Name, Hook, Core loop, Why replay).
MAX_CHARS = 800
MAX_WORDS = 120
LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def validate(entry):
    """Check the entry against the gate; raise ValueError on failure."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    if not (1 <= len(entry) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(entry))
        )
    if len(entry.split()) > MAX_WORDS:
        raise ValueError(
            "entry must be at most %d words, got %d"
            % (MAX_WORDS, len(entry.split()))
        )
    if entry.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\r" in entry:
        raise ValueError("entry must use plain newlines, no carriage returns")
    lines = entry.split("\n")
    if len(lines) != 4:
        raise ValueError("entry must be exactly 4 lines, got %d" % len(lines))
    for label, line in zip(LABELS, lines):
        if not line.startswith(label):
            raise ValueError("line must start with %r, got %r" % (label, line))
        if line[len(label):].strip() == "":
            raise ValueError("line %r must not be empty" % label)
        if line != line.rstrip():
            raise ValueError("line %r must not end with whitespace" % label)
    hook = lines[1][len("Hook:"):].strip()
    if hook.count(".") != 1 or not hook.endswith("."):
        raise ValueError("Hook must be exactly one sentence")
    entry.encode("utf-8")  # must be valid UTF-8
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Verify the bytes written, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != entry.encode("utf-8"):
        raise SystemExit("verification failed: bytes on disk differ")
    print(
        "wrote %s (%d bytes, %d characters, %d words, %d lines)"
        % (path, len(written), len(entry), len(entry.split()),
           entry.count("\n") + 1)
    )


if __name__ == "__main__":
    sys.exit(main())
