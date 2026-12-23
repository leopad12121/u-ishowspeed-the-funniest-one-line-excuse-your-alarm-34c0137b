#!/usr/bin/env python3
"""Write the alarm clock's one-line excuse to /output/entry.txt.

The competition asks for exactly one line of at most 160 characters:
the alarm clock's excuse for not waking you, in the clock's own voice.
The line opens with the apology, counts 1,903 mornings of being begged
for nine more minutes, then confesses that the clock took them first
and overslept its own alarm — the guilty snooze turned on itself.

Set MAKEFUN_OUTPUT_DIR to redirect the output directory for local tests;
by default the entry is written to /output/entry.txt.

The line measures 125 characters, inside the 160-character gate; the
exact length is pinned by assertion below so any future edit that
changes the wording fails loudly instead of drifting over the limit.
"""

import os
from pathlib import Path

MESSAGE = (
    "I'm so sorry: after 1,903 mornings of you begging for nine more "
    "minutes, I finally took them first: I overslept my own alarm."
)


def main() -> None:
    assert "\n" not in MESSAGE, "entry must be a single line"
    assert len(MESSAGE) == 125, f"expected exactly 125 chars, got {len(MESSAGE)}"
    assert 1 <= len(MESSAGE) <= 160, f"length {len(MESSAGE)} outside 1-160"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    print(f"wrote {len(MESSAGE)} chars to {entry_path}")


if __name__ == "__main__":
    main()
