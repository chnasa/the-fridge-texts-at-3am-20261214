"""The Fridge Texts at 3AM — make.fun program/v1 entry.

Writes one line (158 of the 160 allowed chars) to /output/entry.txt: the
fridge texting its owner at 3:02 a.m. The line won a 14-variant pairwise
tournament, then a judge panel asked for the sender and time to be explicit,
so the opening names both while the group-chat vote and the abstention
payoff stay untouched. Deterministic, no dependencies, no clock, no random.
"""

import os
import stat

MAX_CHARS = 160
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"  # harness override; default is /output

ENTRY = (
    "3:02 a.m., your fridge here. the freezer started a group chat about you: "
    "peas voted 9-2 you'll be back at 3:20 pretending it's for water. "
    "i abstained. barely."
)


def validate(text):
    """Reject anything the grader would: empty, multi-line, or over budget."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    return text


def output_path():
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, ENTRY_FILENAME)


def write_entry(path, text):
    """Write UTF-8 with a single trailing newline, overwriting any old file."""
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(validate(text) + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644


def main():
    write_entry(output_path(), ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
