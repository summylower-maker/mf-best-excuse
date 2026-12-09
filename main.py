"""One-line entry runner: place entry.txt where the grader looks for it."""

import os
import sys

ENTRY = "entry.txt"
DEFAULT_DIR = "/output"


def entry_source():
    base = os.path.dirname(os.path.realpath(__file__))
    return os.path.join(base, ENTRY)


def output_target():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_DIR
    return os.path.join(directory, ENTRY)


def copy_entry():
    with open(entry_source(), encoding="utf-8") as source:
        content = source.read()
    if not content.strip():
        raise ValueError("entry.txt is empty, nothing to submit")
    target = output_target()
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as dest:
        dest.write(content)


if __name__ == "__main__":
    try:
        copy_entry()
    except OSError as exc:
        print(f"failed to deliver entry: {exc}", file=sys.stderr)
        sys.exit(1)
