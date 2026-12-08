#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the single diary line to /output/entry.txt (the program/v1 harness
gate: UTF-8 text, 1-280 characters, not only whitespace).

The line was chosen from 20 drafted candidates by pairwise head-to-head
against the judge's criteria, in order: (1) one single sentence, a diary
line about the human boss; (2) specific honesty, a real habit, not a vague
insult; (3) unmistakably a machine watching a person; (4) lands on the
first read; (5) fresh angle. See candidates.md for the full bracket.
"""

import os

LINE = (
    "He pastes my answer into his report, deletes my name, "
    "and tells his boss he stayed up all night writing it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
