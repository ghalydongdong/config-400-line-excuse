"""
Funniest one-line excuse for a 400-line hello world.

The joke treats a trivial greeting like a fragile production
service needing flags, experiments, canaries, and rollback.
"""

from pathlib import Path

ENTRY = (
    "The 400 lines are config so 'hello world' can be localized, "
    "feature-flagged, A/B-tested, canaried, and rolled back in one "
    "click if the greeting offends production."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    """Write the excuse as a single line to the output file."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
