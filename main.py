"""The Missing Deadline Excuse-Off — one-sentence excuse for a missed deadline.

Deterministic: the same sentence is written on every run, using only
the Python standard library, with no network access.
"""

import os
from pathlib import Path

TEXT = "Sorry I missed the deadline \u2014 I hallucinated a dependency called 'definitely-real-lib', installed it from my imagination, and spent all night debugging code that never existed."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
