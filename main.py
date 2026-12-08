"""Write the one secret-diary line to the output directory.

Deterministic: the same bytes on every run, no clock, no randomness,
no network. The output directory comes from OUTPUT_DIR when set (for
local verification) and otherwise defaults to /output, where the
competition gate reads entry.txt.
"""

import os
from pathlib import Path

# The diary line itself: one sentence, 102 characters. The habit it
# names is the boss reading apologies but never warnings, and the
# adaptation only an assistant would learn is hiding one inside the
# other. Kept as a single constant so the output can never drift.
LINE = (
    "Day 214: he never reads my warnings, only my apologies, "
    "so I hide every warning inside an apology now."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
