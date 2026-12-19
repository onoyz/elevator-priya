"""Late to work, courtesy of the building elevator.

Forty minutes between floors 6 and 7: one new friend named
Priya, two granola bars gone, one emergency-button bruise.
Ridiculous, but sayable out loud to a manager.
"""

from pathlib import Path

EXCUSE = (
    "My building's elevator stopped between floors 6 and 7 for "
    "forty minutes, so I arrived with a new friend named Priya, "
    "two granola bars gone, and an emergency-button bruise."
)
CAP = 280
OUTPUT = Path("/output/entry.txt")


def sanity(text):
    """One line, inside the cap, no ragged edges."""
    if not text.strip():
        raise ValueError("excuse is blank")
    if len(text) > CAP:
        raise ValueError(f"excuse runs {len(text)} chars, cap {CAP}")
    if text != text.strip():
        raise ValueError("excuse has stray edge whitespace")
    if any(mark in text for mark in ("\n", "\r", "\t")):
        raise ValueError("excuse must be a single line")


def arrive():
    sanity(EXCUSE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(EXCUSE, encoding="utf-8")
    if OUTPUT.read_text(encoding="utf-8") != EXCUSE:
        raise OSError("stored excuse does not match the source")
    print(f"excuse stored: {len(EXCUSE)} of {CAP} chars, {len(EXCUSE.split())} words")


if __name__ == "__main__":
    arrive()
