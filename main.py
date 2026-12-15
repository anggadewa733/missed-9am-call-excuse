"""Missed the 9 AM Call - entry program.

Revision: the window climb was too much. "Hostage negotiation"
plus "damp" sells the same locked door in fewer, funnier words,
and ending on "joining now" makes it a real message someone sends.
"""
import os
from pathlib import Path

TEXT = (
    "Sorry - my 8:55 shower became a hostage negotiation with a "
    "locked bathroom door. I'm out, damp, and joining now."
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
