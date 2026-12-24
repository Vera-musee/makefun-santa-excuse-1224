"""Santa's Funniest Excuse for the Wrong Gift.

Writes the entry line to $OUTPUT_DIR/entry.txt (default /output).
Pure standard library; the length guard keeps the line within the bounty limit.
"""
import os
from pathlib import Path


class SantaExcuse:
    """Three excuses, escalating to a union vote."""

    LIMIT = 200

    def __init__(self):
        self.excuses = [
            "your chimney was blocked",
            "your list was in crayon",
            "honestly the reindeer union voted to guess",
        ]

    def render(self):
        listed = ", ".join(self.excuses[:-1]) + f", and {self.excuses[-1]}"
        line = f"Ho ho ho \u2014 {listed}."
        assert len(line) <= self.LIMIT, len(line)
        return line


def output_path():
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SantaExcuse().render() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
