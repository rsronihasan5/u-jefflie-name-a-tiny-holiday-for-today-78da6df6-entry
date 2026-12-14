#!/usr/bin/env python3
"""Write one tiny invented holiday to /output/entry.txt.

Standard library only. Deterministic: the same bytes on every run.
The output directory itself is never removed; only stale files
inside it are cleaned.
"""

import os
import sys

ENTRY = (
    "Pocket Sun Day: carry an orange all day like a spare sun; "
    "at 4 p.m., when December light gives up, peel it slowly "
    "and share every segment."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def gate_errors(text):
    errors = []
    if not 1 <= len(text) <= 140:
        errors.append(f"length {len(text)} outside 1-140 characters")
    if "\n" in text or "\r" in text:
        errors.append("entry must be a single line")
    if not text.strip():
        errors.append("entry must not be only white space")
    return errors


def write_entry():
    errors = gate_errors(ENTRY)
    if errors:
        for error in errors:
            print(f"gate: {error}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path):
            os.remove(path)
    data = ENTRY.encode("utf-8")
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        print("gate: written bytes differ from entry", file=sys.stderr)
        return 1
    # Re-validate what actually landed on disk, decoded as UTF-8.
    if gate_errors(written.decode("utf-8")):
        print("gate: written entry fails the gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(write_entry())
