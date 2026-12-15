"""Missed the 9 AM Call - entry program.

Draft idea: no alarm clock, no traffic. A locked bathroom door at
8:55 is specific, believable, and just humiliating enough to forgive.
Cap is 120 characters, so every word has to pay rent.
"""
import os
from pathlib import Path

TEXT = (
    "Sorry I missed the 9 AM call - I was locked in my own "
    "bathroom and had to climb out the window."
)


def send() -> Path:
    # The harness reads entry.txt from MAKEFUN_OUTPUT_DIR (or /output).
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / "entry.txt"
    path.write_text(TEXT + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    print(send().read_text(encoding="utf-8").strip())
