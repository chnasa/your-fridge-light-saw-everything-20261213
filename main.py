"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry.

The brief asks for exactly one funny line (at most 160 characters) in
the voice of the fridge light at 3 a.m. It must name a specific
leftover, quote the excuse given at the time, say who gets blamed at
breakfast, and land its turn in the final clause.

The line below was chosen by a pairwise tournament and then tightened
once (the unnamed roommate became Dave, so the breakfast blame has a
face). It uses 150 of the 160 characters: the specific count ("last 2
slices"), the quoted excuse, and the closing flip — the light itself
is "the bad they feared" — all need the room, and trimming any of
them flattens the joke. The text is final; this module's only job is
to write it out byte-for-byte, deterministically, every run.
"""

import os

# Brief limits, kept next to the line so a future edit that breaks
# them fails loudly in validate() instead of at grading time.
MAX_CHARS = 160
ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"

LINE = 'I watched you finish the last 2 slices of pepperoni pizza at 3 a.m., "saving them from going bad"; blame Dave at breakfast \u2014 I am the bad they feared.'

def validate(line):
    """Fail fast if the line ever stops meeting the brief.

    One line only, non-empty, within the character budget. Checked on
    every run so a careless future edit cannot silently ship an
    over-length or multi-line entry.
    """
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, brief allows at most %d"
            % (len(line), MAX_CHARS)
        )
    return line


def output_path():
    """Where the grader expects the entry.

    MAKEFUN_OUTPUT_DIR overrides the default /output so the same
    script can be verified locally in a scratch directory.
    """
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, ENTRY_FILENAME)


def write_entry(path, line):
    """Write the line as UTF-8 with a single trailing newline.

    newline="\\n" pins the line ending on every platform, and the
    explicit chmod keeps the file world-readable (0644) regardless of
    the umask the grader runs under. Re-running overwrites any stale
    entry.txt from a previous run with identical bytes.
    """
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    write_entry(output_path(), validate(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
