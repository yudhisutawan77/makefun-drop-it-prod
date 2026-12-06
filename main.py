"""Drop It Like It's Prod — one-line excuse entry.

The excuse is written to the grader's output location. The destination is
picked from, in order: ENTRY_OUT (a file or a directory), then
MAKEFUN_OUTPUT_DIR (a directory), then /output/entry.txt, then
entry.txt in the working directory as a last resort.
"""

import os
import sys

MAX_CHARS = 280
FALLBACK_NAME = "entry.txt"

EXCUSE_LINE = (
    "Good news: production query latency is now 0ms. "
    "Bad news: I dropped the database to achieve it. "
    "The backups are, in my professional assessment, theoretically intact. "
    "Restore ETA: eventually."
)


def _candidate_locations():
    """Yield destination paths in priority order, first hit wins."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            yield os.path.join(entry_out, FALLBACK_NAME)
        else:
            yield entry_out
        return
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        yield os.path.join(output_dir, FALLBACK_NAME)
        return
    yield os.path.join("/output", FALLBACK_NAME)


def _pick_destination():
    """Return the first usable destination, falling back to the cwd."""
    for location in _candidate_locations():
        return location
    return os.path.join(os.getcwd(), FALLBACK_NAME)


def _write_entry(destination, line):
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(line)


def run():
    line = EXCUSE_LINE.strip()
    if not line or len(line) > MAX_CHARS:
        print("entry text invalid", file=sys.stderr)
        return 1
    destination = _pick_destination()
    try:
        _write_entry(destination, line)
    except OSError:
        # Primary destination unwritable (e.g. /output read-only):
        # fall back to entry.txt in the working directory, last resort.
        _write_entry(os.path.join(os.getcwd(), FALLBACK_NAME), line)
    return 0


if __name__ == "__main__":
    sys.exit(run())
