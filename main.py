#!/usr/bin/env python3
"""Fridge Roast entry: writes one roast line to /output/entry.txt."""

import os
import sys

LINE = (
    "My smart fridge rebooted overnight for a firmware update, melted the ice, "
    "soured the milk, and still woke me up to ask if I'd rate the update five stars."
)
MAX_CHARS = 200
DEFAULT_OUT = "/output/entry.txt"


def validate(line):
    if not isinstance(line, str):
        raise TypeError("entry line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError("entry length out of range: %d" % len(line))
    line.encode("utf-8")
    return line


def write_entry(path, line):
    folder = os.path.dirname(os.path.abspath(path))
    os.makedirs(folder, exist_ok=True)
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as handle:
        handle.write(line.encode("utf-8"))
    os.replace(tmp_path, path)


def read_back(path):
    with open(path, "rb") as handle:
        return handle.read().decode("utf-8")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = argv[0] if argv else os.environ.get("OUTPUT_PATH", DEFAULT_OUT)
    line = validate(LINE)
    write_entry(out_path, line)
    written = read_back(out_path)
    if written != line:
        raise RuntimeError("read-back mismatch")
    validate(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
