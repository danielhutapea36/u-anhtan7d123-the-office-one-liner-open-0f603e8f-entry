"""One office joke, written to /output/entry.txt.

The joke is built from three short clauses joined in order, so the
punch lands on the last one: a burnout webinar that is itself the
burnout. Nothing is read from the network, the disk, or the
environment beyond the output directory; the same bytes come out
on every run.
"""

import os
import sys

# The joke, kept as its three clauses so each one can be checked.
CLAUSE_SETUP = "HR sent a wellness webinar about burnout"
CLAUSE_TIME = "scheduled it for 6pm"
CLAUSE_PUNCH = "and marked it mandatory"

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280
OUTPUT_NAME = "entry.txt"


def build_joke():
    """Join the clauses into the single submitted line."""
    return CLAUSE_SETUP + ", " + CLAUSE_TIME + ", " + CLAUSE_PUNCH + "."


def gate_problems(text):
    """Return a list of gate failures; empty means the text passes."""
    problems = []
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        problems.append(
            "length %d outside %d-%d characters"
            % (len(text), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if not text.strip():
        problems.append("text is only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("text spans more than one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("text contains a control character")
    if not any(ch.isalpha() for ch in text):
        problems.append("text contains no letters")
    if text != text.strip():
        problems.append("text has leading or trailing whitespace")
    return problems


def output_path():
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR, else /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, OUTPUT_NAME)


def emit(text):
    """Write the text, then read it back and compare byte for byte."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    encoded = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(encoded)
    with open(path, "rb") as handle:
        back = handle.read()
    if back != encoded:
        raise SystemExit("read-back mismatch: wrote %d bytes, read %d"
                         % (len(encoded), len(back)))
    return path, len(encoded)


def main(argv=None):
    joke = build_joke()
    problems = gate_problems(joke)
    if problems:
        for problem in problems:
            print("gate failed: " + problem, file=sys.stderr)
        return 1
    path, nbytes = emit(joke)
    print("wrote %s (%d characters, %d bytes)" % (path, len(joke), nbytes))
    return 0


if __name__ == "__main__":
    sys.exit(main())
