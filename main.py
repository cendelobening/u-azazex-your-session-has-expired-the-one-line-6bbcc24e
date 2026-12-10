#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes a single line -- the expired-session notice, rewritten to hurt --
to /output/entry.txt. Pure standard library, deterministic.

The joke is built in two beats: the setup lists everything the site
remembered about you, and the punchline is the one thing it did not.
"""

import os
import sys

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199
MIN_CHARS = 1


class GateError(ValueError):
    """The line would fail the competition's gate scorer."""


SETUP = "Your session has expired. Please log in again \u2014 we saved your "
KEPT = "password, your theme, and your cookie settings."
PUNCH = "Just not your work."


def build_line():
    """Assemble the notice: setup, the things kept, then the punchline."""
    return " ".join([SETUP + KEPT, PUNCH])


def check_gate(text):
    """Mirror the sealed gate: UTF-8, 1-199 chars, one non-blank line."""
    text.encode("utf-8")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise GateError("line is %d chars, gate needs %d-%d"
                        % (len(text), MIN_CHARS, MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise GateError("line must be a single line")
    if not text.strip():
        raise GateError("line must not be only white space")
    return text


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    payload = (text + "\n").encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, payload)
    finally:
        os.close(fd)
    os.chmod(path, 0o644)


def main():
    try:
        line = check_gate(build_line())
    except GateError as exc:
        print("gate check failed: %s" % exc, file=sys.stderr)
        raise SystemExit(1)
    write_entry(OUTPUT_PATH, line)


if __name__ == "__main__":
    main()
