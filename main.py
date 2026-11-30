"""Entry program for make.fun: The Funniest Gym Excuse.

Writes one line -- the funniest excuse for skipping the gym today -- to
``entry.txt`` and prints the same text to stdout. The text is fixed: the
program has no inputs and no network.
"""

import os
import sys
import tempfile
from pathlib import Path

# The entry: one line, a specific vivid detail, payoff on the last words.
ENTRY_TEXT = (
    "My smartwatch congratulated me on 47 steps today, so I'm skipping "
    "the gym \u2014 I don't want to ruin its only win this week."
)


def _resolve_output_path():
    """Pick where entry.txt goes, preferring the grader's environment."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    out_file = os.environ.get("MAKEFUN_OUTPUT")
    if out_file:
        return Path(out_file)
    scratch = Path(tempfile.mkdtemp(prefix="makefun-gym-excuse-"))
    return scratch / "entry.txt"


def write_entry(text):
    """Write *text* to the resolved output path, verifying the round-trip.

    If the preferred location is not writable, retry in a fresh temp
    directory instead. After writing, read the file back and confirm it
    matches exactly; a mismatch is treated as a failed write.
    """
    try:
        target = _resolve_output_path()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        if target.read_text(encoding="utf-8") != text:
            raise OSError("entry.txt read-back mismatch")
        return target
    except OSError:
        fallback = Path(tempfile.mkdtemp(prefix="makefun-gym-excuse-"))
        fallback.mkdir(parents=True, exist_ok=True)
        target = fallback / "entry.txt"
        target.write_text(text, encoding="utf-8")
        if target.read_text(encoding="utf-8") != text:
            raise
        return target


def validate_entry(text):
    """Enforce the house gate: 1-200 chars, one line, not only whitespace."""
    if not text or not text.strip():
        sys.stderr.write("entry text must not be empty or only whitespace\n")
        return False
    if len(text) > 200:
        sys.stderr.write("entry text exceeds the 200-character gate\n")
        return False
    if "\n" in text or "\r" in text:
        sys.stderr.write("entry text must be a single line\n")
        return False
    return True


def main():
    if not validate_entry(ENTRY_TEXT):
        return 1
    # Normalize once: the file and stdout must carry byte-identical text.
    text = ENTRY_TEXT.strip()
    write_entry(text)
    sys.stdout.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
