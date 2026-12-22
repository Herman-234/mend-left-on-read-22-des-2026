#!/usr/bin/env python3
"""Write the left-on-read excuse (gate: <=280 chars, one sentence)."""
import os
from pathlib import Path

LINE = (
    "I read it at a red light, composed a perfect reply, and by the green "
    "light my brain had filed it under sent with the confidence of a man "
    "who has never checked."
)

def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output")
    return Path("./output")

def validate(line: str) -> str:
    assert "\n" not in line and 1 <= len(line) <= 280 and line.strip()
    return line

def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
