"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Writes one line — the text a houseplant sends its owner after a week
without water — to /output/entry.txt. Deterministic, no network.
ENTRY_OUTPUT may override the path for local testing only; the default
is the harness path.
"""

import os

LINE = (
    "A week, no water, no text: congrats, you ghosted someone "
    "literally rooted in this relationship."
)

DEFAULT_OUTPUT = "/output/entry.txt"
FALLBACK_OUTPUT = os.path.join("output", "entry.txt")


def write_line(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


def main():
    # Gate guard: the sealed scorer accepts 1-160 UTF-8 characters.
    assert 1 <= len(LINE) <= 160, len(LINE)
    target = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    try:
        write_line(target)
    except OSError:
        if target != DEFAULT_OUTPUT:
            raise
        write_line(FALLBACK_OUTPUT)


if __name__ == "__main__":
    main()
