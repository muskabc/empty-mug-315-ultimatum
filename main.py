#!/usr/bin/env python3
"""Write one text message from an empty desk mug at 3 PM.

The message is written to ``entry.txt`` in the output directory:
``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``.
"""

import os
from pathlib import Path

# The mug has been empty since noon and is negotiating from weakness.
TEXT = (
    "3pm. hi, it's your mug — empty since noon, and the pens are "
    "circling. pen-holder life looks stable. refill me by 3:15 or lose me."
)


def main() -> None:
    # Self-check the gate before writing: 1-160 characters, real content.
    if not 1 <= len(TEXT) <= 160:
        raise ValueError(f"text is {len(TEXT)} characters, must be 1-160")
    if not TEXT.strip():
        raise ValueError("text must not be only whitespace")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        # The harness may provide a pre-made output directory; if creating
        # it is not permitted, still try writing into it below.
        pass

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(TEXT, encoding="utf-8")
    # Make sure the result is readable by whoever collects it.
    try:
        entry_path.chmod(0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
