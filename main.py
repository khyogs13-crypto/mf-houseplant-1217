#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to /output/entry.txt."""

from pathlib import Path

# Escalation in one breath: neglect counted (day 7, 3 leaves), dignity
# (the will), replacement (Biscuit, thimble), then the deadpan firing.
LINE = (
    "Kevin, day 7 unwatered: I've lost 3 leaves, written my will, and "
    "promoted Biscuit the cat to gardener. She uses a thimble. You're fired."
)

assert 1 <= len(LINE) <= 160, "gate: entry.txt must be 1-160 characters"


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
