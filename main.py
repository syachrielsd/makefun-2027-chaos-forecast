#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open.

Writes one line forecasting how chaotic the 2027 economic crisis will be:
a headline, a queue, and a thing a person would say out loud when it happens.
The line was picked by an internal pairwise tournament over 32 candidates,
judged on the bounty brief's criteria order (on-topic, specific scene,
memorable cadence, believable economics).
"""

import os
from pathlib import Path

LINE = 'The 2027 headline reads: "3 banks closed Tuesday." The line at the door reads: "We were here Monday."'


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
