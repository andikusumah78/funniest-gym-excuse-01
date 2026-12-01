"""The Funniest Gym Excuse.

Writes one original one-line excuse for skipping the gym today to
/output/entry.txt. Pure standard library.
"""

import os

LINE = "I was going to the gym, but my yoga mat filed a request for a blanket instead of a workout \u2014 it has seen more naps than downward dogs, and I respect its seniority."

# The gate allows 1-200 characters; keep the limit in one place so the
# writer and the validator can never disagree about it.
MAX_CHARS = 200


def entry_output_path():
    """Return the entry output path, honouring MAKEFUN_OUTPUT_DIR."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def validate_line(line):
    """Check the line satisfies the bounty gate: 1-200 chars, not blank."""
    if not isinstance(line, str):
        raise TypeError("entry line must be a string")
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line must be at most %d characters" % MAX_CHARS
        )
    return line


def main():
    line = validate_line(LINE)
    path = entry_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # Read the file back: a partial or failed write must fail loudly
    # here instead of shipping a truncated excuse to the grader.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != line + "\n":
        raise RuntimeError("entry.txt did not round-trip: %r" % written)


if __name__ == "__main__":
    main()
