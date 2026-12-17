"""Entry writer for the "Just One More Dependency" bounty.

The whole program does one small thing, which is more than can be
said for the dependency tree it jokes about: it writes a single
line to ``entry.txt`` in the output directory and stops. Nothing
is read from disk and nothing is fetched, so the line is a fixed
string and every run produces identical bytes: 109 characters of
confession-avoidance plus one trailing newline.
"""

import os

ENTRY_LINE = (
    "One more dependency: a bug with 317 transitive suspects "
    "is a mystery; a bug that's only mine is a confession."
)
FALLBACK_DIR = "/output"
ENTRY_NAME = "entry.txt"


def entry_path():
    """Resolve where the entry file belongs.

    The grader names a fresh directory through the
    ``MAKEFUN_OUTPUT_DIR`` environment variable; without it, the
    conventional ``/output`` directory is the destination.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", FALLBACK_DIR)
    return os.path.join(chosen, ENTRY_NAME)


def write_line(path):
    """Write the entry line to ``path`` and make it world-readable.

    The parent directory is created when missing, so a brand-new
    output directory needs no preparation. Permissions are set to
    0o644 after writing, whatever umask the process inherited, so
    the grader can always read the file back.
    """
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(path, 0o644)


def main():
    """Write the one line and finish; no suspects were consulted."""
    write_line(entry_path())


if __name__ == "__main__":
    main()
