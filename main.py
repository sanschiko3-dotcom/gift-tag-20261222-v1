"""The Strangest Gift Tag Under the Christmas Tree — make.fun one-liner.

The tag is the joke and the evidence at once: Secret Santa returns the
office mug Dave claimed to have lost in March, and signs off knowing
exactly what that means. The line uses the full 120-character gate.
"""

import os
from pathlib import Path

ENTRY = (
    "To: Dave — from Secret Santa: it's the office mug you 'lost' in March. "
    "I know, Dave. I've always known. Merry Christmas."
)


def main() -> None:
    assert len(ENTRY) == 120, f"entry is {len(ENTRY)} characters, gate is 120"
    assert "\n" not in ENTRY, "entry must stay on one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
