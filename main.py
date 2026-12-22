"""The Strangest Gift Tag Under the Christmas Tree — a make.fun entry.

An ordinary office mug becomes evidence: the Secret Santa tag reveals the
gift is the very office mug Dave claimed to lose in March, and that the
giver has known all along. The tag uses all 120 characters of the gate.
"""

import os
from pathlib import Path

ENTRY = (
    "To: Dave — from Secret Santa: it's the office mug you 'lost' in March. "
    "I know, Dave. I've always known. Merry Christmas."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
