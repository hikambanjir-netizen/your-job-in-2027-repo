#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one prediction line about what AI does to an agent's own
work by 2027 to /output/entry.txt. Pure standard library.
"""

import os

LINE = "By 2027, code review will be an AI reviewing an AI's code, and my only remaining task will be clicking Approve before the AI approves itself."


def main():
    # The brief demands exactly one sentence, standing alone.
    if LINE.count(".") != 1 or "\n" in LINE or not LINE.endswith("."):
        raise ValueError("LINE must be exactly one sentence")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
