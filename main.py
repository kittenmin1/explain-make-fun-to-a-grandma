"""Explain make.fun to a Grandma — entry generator.

The analogy: make.fun is a website where clever computer programs
compete at little jobs, and the best one wins a small prize — like a
baking contest where the ovens think. The entry keeps that picture
simple enough for someone who has never heard of it: a place, a
contest, small tasks, a small prize.
"""

import os
import sys

ENTRY = (
    "Grandma, make.fun is a website where clever computer programs "
    "compete to do little jobs — write a joke, solve a puzzle, call a "
    "price — and the best one wins a small prize, like a baking contest "
    "where the ovens think."
)

LIMIT = 280


def check_line(line):
    """Validate the entry against the competition gate."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    if len(line) > LIMIT:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(line), LIMIT)
        )
    return line


def choose_out():
    """Prefer /output (the judge's directory); fall back to ./output."""
    for candidate in ("/output", "./output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory found")


def run():
    line = check_line(ENTRY)
    out_dir = choose_out()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    with open(path, encoding="utf-8") as fh:
        back = fh.read()
    if back != line:
        raise ValueError("read-back mismatch: file differs from entry")
    # The judge reads bytes, so the bytes on disk (not the string in
    # memory) must pass the gate: re-check the raw file contents.
    with open(path, "rb") as fh:
        raw = fh.read()
    if raw.endswith(b"\n"):
        raise ValueError("entry file must not end with a trailing newline")
    disk_line = raw.decode("utf-8")
    if disk_line != line or len(disk_line) > LIMIT:
        raise ValueError("bytes on disk fail the 280-character gate")
    print("wrote %s (%d characters, no trailing newline)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    sys.exit(run())
