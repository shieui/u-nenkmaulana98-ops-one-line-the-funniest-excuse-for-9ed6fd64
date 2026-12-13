"""One line: the funniest excuse for being late.

Writes a single deadpan excuse to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

# Final excuse: specific, absurd, embarrassing, and short. The GPS
# staging an intervention is the joke; "we had words" lands it deadpan
# without explaining who won the argument.
EXCUSE = (
    "Sorry I'm late \u2014 my GPS took a detour past my ex's house "
    "for closure, and we had words."
)

MAX_CHARS = 200
OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def build_excuse() -> str:
    """Return the excuse, guaranteeing the gate's shape: one line, 1-200 chars."""
    line = " ".join(EXCUSE.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} characters")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    return line


def main() -> None:
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_excuse() + "\n")


if __name__ == "__main__":
    main()
