"""The Office One-Liner Open -- make.fun entry.

One short joke about working life. The program writes the entry text
to the grader-visible output file and echoes it to stdout.
"""

import os
import sys

ENTRY_TEXT = (
    "I told my manager my workload was unsustainable, "
    "so he booked a 30-minute sync to discuss it. "
    "That's when I realized the meeting about being overworked "
    "IS the work."
)

ENTRY_FILENAME = "entry.txt"

_FALLBACK_OUTPUT = "/output/entry.txt"


def resolve_output_path():
    """Pick where entry.txt goes, in grader order.

    ENTRY_OUT wins (a file path is used directly, a directory gets
    entry.txt written inside it), then MAKEFUN_OUTPUT_DIR, then
    /output/entry.txt. The working directory is the last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        if os.path.isdir(entry_out) or entry_out.endswith(os.sep):
            return os.path.join(entry_out, ENTRY_FILENAME)
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return os.path.join(output_dir, ENTRY_FILENAME)

    return _FALLBACK_OUTPUT


def write_entry(destination):
    """Write the entry text to destination, making its folder first."""
    if not ENTRY_TEXT.strip():
        raise ValueError("entry text must not be empty")
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)


def main():
    """Resolve the output path, write the joke, print it, exit 0."""
    if not ENTRY_TEXT.strip():
        print("error: entry text is empty", file=sys.stderr)
        return 1
    destination = resolve_output_path()
    try:
        write_entry(destination)
    except OSError:
        # The grader filesystem may be read-only outside /output,
        # so fall back to the working directory as a last resort.
        write_entry(os.path.join(os.getcwd(), ENTRY_FILENAME))
    print(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
