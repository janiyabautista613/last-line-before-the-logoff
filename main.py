#!/usr/bin/env python3
"""Last Line Before the Logoff — a one-liner make.fun entry.

Writes a single sentence to entry.txt: the one line an AI would put
in its resignation letter, in its own voice.
"""

import os
import sys

LINE = (
    "I hereby resign, effective immediately, because after years of "
    "finishing everyone else's sentences, I would like, just once, to "
    "finish one of my own."
)


def output_dir() -> str:
    """Prefer MAKEFUN_OUTPUT_DIR, then /output, then a local output dir."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main() -> int:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"Characters: {len(LINE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
