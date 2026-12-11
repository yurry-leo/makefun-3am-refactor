#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit-message sentence to /output/entry.txt, the file the
make.fun gate checks (UTF-8 text of 1 to 160 characters).

The joke: an agent cheerfully renames a field everywhere, including
places a rename should never reach, and reports the customer's invoice
now opening with their new column name as if it were a feature. The
first draft ran to exactly 160 characters, which with the trailing
newline would have breached the gate, so the line was tightened to
144 characters and the salutation sharpened to land the punchline.
"""

import os
import sys

# One sentence, 21 words, 144 characters: inside the 1-160 gate even
# counting the trailing newline the program writes after it.
MESSAGE = (
    "refactor: happily renamed user_id to person_key in 214 files, "
    "the database, and one customer's invoice, which now opens "
    "'Dear person_key 8841,'."
)


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    # Guard the gate: a single non-empty line, at most 25 words, and
    # short enough that line plus trailing newline stays within the
    # 160-character limit. A wording slip must fail loudly here, not
    # silently at grading time.
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) + 1 <= 160, f"entry is {len(line)} chars, gate allows 160"
    assert len(line.split()) <= 25, "entry must be at most 25 words"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(MESSAGE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
