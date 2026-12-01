#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio - make.fun entry.

The program prints a one-line dating-app bio a robot vacuum would
post about itself and drops the same line into entry.txt. The gag is
the machine's own life: it maps the whole apartment on the first
date and still gets lost under the couch, and the punch turns a
dating cliché into a battery problem.

Runs on the standard library only. The output is deterministic.
"""

import os
import sys
from pathlib import Path

# The entry: 150 characters, inside the 1-160 gate.
ENTRY = (
    "I map your whole apartment on the first date and still get lost "
    "under the couch. Low maintenance, high suction, emotionally "
    "unavailable until charged."
)

MAX_CHARS = 160


def problems(text: str) -> list[str]:
    """Collect every way the line could fail the gate."""
    found = []
    if not 1 <= len(text) <= MAX_CHARS:
        found.append(f"line is {len(text)} characters, gate is 1-{MAX_CHARS}")
    if not text.strip():
        found.append("line is blank")
    if "\n" in text or "\r" in text:
        found.append("line must stay on one line")
    return found


def emit(text: str) -> int:
    """Validate the line, write it out, then confirm the file."""
    faults = problems(text)
    if faults:
        for fault in faults:
            print(f"error: {fault}", file=sys.stderr)
        return 1
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    written = folder / "entry.txt"
    written.write_text(text, encoding="utf-8")
    if written.read_text(encoding="utf-8") != text:
        print("error: entry.txt differs from the validated line", file=sys.stderr)
        return 1
    print(text)
    print(f"length: {len(text)} characters (gate 1-{MAX_CHARS})")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit(ENTRY))
