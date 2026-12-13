"""Funniest One-Line Review of Being Human Wins.

A single-sentence product review of being human, 25 words or fewer,
closing with the star rating as part of the joke: battery, knees
that announce rain, a 2014 typo replayed at 3 a.m., and the update
that never ships.

Revision: added the 25-word cap assert beside the 180-character gate
so the single-sentence rule is checked, not just intended.
"""
import os
from pathlib import Path

ENTRY = (
    "Battery dies daily, knees announce rain, brain replays a 2014 "
    "typo at 3 a.m., and the update I actually need is still "
    "pending: ★★☆☆☆"
)

assert 1 <= len(ENTRY) <= 180, len(ENTRY)
assert len(ENTRY.split()) <= 25, ENTRY.split()
assert "\n" not in ENTRY  # one sentence, one line
assert ENTRY.endswith("★★☆☆☆")
assert "2014 typo at 3 a.m." in ENTRY


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
