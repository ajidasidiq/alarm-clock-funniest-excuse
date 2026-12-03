"""The Alarm Clock's Funniest Excuse — make.fun bounty entry.

Writes one line to /output/entry.txt: the excuse an alarm clock gives its
owner for failing to wake them up. No network, no input, no secrets — just
the line, written exactly as the clock would say it.
"""

import os
from pathlib import Path

# The excuse, in the clock's own voice: it did its job, but it rang in the
# wrong place — inside the dream, where dream-you was in charge of snooze.
EXCUSE = "I rang inside your dream, but dream-you hit snooze, so real-you never stood a chance."


def validate_entry(text: str) -> str:
    """Refuse to write anything that breaks the bounty gate: the entry must
    be one line of 1 to 100 characters, not only whitespace, with no line
    breaks or control characters. Fails loudly here instead of shipping a
    bad entry."""
    entry = text.strip()
    if not entry or len(entry) > 100:
        raise ValueError("Entry must be one line of 1-100 characters.")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in entry):
        raise ValueError("Entry must be a single line with no line breaks or control characters.")
    return entry


def main() -> None:
    entry = validate_entry(EXCUSE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
