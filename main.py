"""Funniest One-Line Review of Being Human Wins.

One concrete scene, specific numbers, turn in the last clause,
per the winner patterns in the make.fun playbook.
"""
import os
from pathlib import Path

ENTRY = 'Battery dies daily, knees announce rain, brain replays a 2014 typo at 3 a.m., and the update I actually need is still pending: ★★☆☆☆'

assert 1 <= len(ENTRY) <= 180, len(ENTRY)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
