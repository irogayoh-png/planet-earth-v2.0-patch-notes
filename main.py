"""Planet Earth v2.0 Patch Notes.

One line, at most 180 characters: a software changelog entry for
Planet Earth version 2.0. Deterministic, standard library only, no
network, no randomness, no reading of anything outside this file.

The entry: evolution finally gets a progress bar, and the bar has
been sitting at 99% for 300,000 years. The joke is the loading bar
everyone has stared at, stretched across all of human history: the
planet shipped the feature, the feature never finished, and nobody
filed a follow-up. The turn lands on the last words, in a flat
engineer's voice, with no setup left over.
"""

import os
import re
import sys

ENTRY = "v2.0: Added a progress bar for evolution. It has been stuck at 99% for 300,000 years."

GATE_MAX_CHARS = 180
# This bounty is Planet Earth v2.0 specifically: the line must open
# with that exact version, not just any version-shaped prefix.
VERSION_OPENING = re.compile(r"^v2\.0: ")


def count_characters(text):
    """Count Unicode code points, the way the gate counts characters."""
    return len(text)


def check_entry(text):
    """Fail loudly unless the line satisfies the bounty gate and stays
    one flat changelog line."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must not have leading/trailing space or double spaces")
    if not VERSION_OPENING.match(text):
        raise ValueError("entry must open with a version like v2.0: ")
    size = count_characters(text)
    if size < 1 or size > GATE_MAX_CHARS:
        raise ValueError(
            "entry is %d characters, must be 1 to %d" % (size, GATE_MAX_CHARS)
        )


def resolve_destination(argv):
    """Where the entry goes: an explicit argument wins, then the
    MAKEFUN_OUTPUT_DIR override used for local runs, then the
    sandbox default. Local runs must never touch /output directly,
    because that directory is shared with other builds."""
    if len(argv) > 1:
        return argv[1]
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    return "/output/entry.txt"


def main(argv):
    check_entry(ENTRY)
    destination = resolve_destination(argv)
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(destination, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("output does not match the validated entry")
    print("wrote %d characters to %s" % (count_characters(written), destination))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
