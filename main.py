"""make.fun entry: Late Again: The One-Line Excuse-Off.

A program whose whole job is to deliver one excuse for arriving late.
The excuse is stored in line.txt; this script validates it (one sentence,
under 140 characters, no blank filler) and writes it to /output/entry.txt
for the judge.
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_PATH = Path("/output/entry.txt")
LIMIT = 140


def read_excuse() -> str:
    raw = (HERE / "line.txt").read_text(encoding="utf-8")
    candidates = [part.strip() for part in raw.splitlines() if part.strip()]
    if len(candidates) != 1:
        print(f"error: line.txt must contain exactly one line, got {len(candidates)}",
              file=sys.stderr)
        sys.exit(1)
    return candidates[0]


def main() -> int:
    excuse = read_excuse()
    if len(excuse) > LIMIT:
        print(f"error: excuse is {len(excuse)} chars, limit is {LIMIT}",
              file=sys.stderr)
        return 1
    if not excuse:
        print("error: excuse is empty", file=sys.stderr)
        return 1
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is the judged line, nothing else.
    OUT_PATH.write_text(excuse, encoding="utf-8")
    print(f"wrote {len(excuse)} chars to {OUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
