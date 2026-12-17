"""One Line: The Funniest Excuse for Being Late to Work.

Writes a single deterministic excuse line to /output/entry.txt.
Falls back to ./output/entry.txt when /output is not writable
(local playtest), so the same program runs in both places.
"""

import os

ENTRY = (
    "Sorry I'm late — I left on time, but my elevator stopped at "
    "every floor to collect everyone else's excuses first."
)


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    # Gate self-check: one line, 1-140 characters, not only whitespace.
    assert "\n" not in ENTRY and ENTRY.strip()
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    # Round-trip check: what landed on disk is exactly the entry.
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY + "\n"


if __name__ == "__main__":
    main()
