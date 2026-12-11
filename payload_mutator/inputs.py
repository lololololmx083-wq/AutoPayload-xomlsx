from __future__ import annotations

import os
import time

from .ui import C, ask, err, info, ok

def load_from_file():
    path = ask("File path")
    path = path.strip().strip('"').strip("'")
    if not path or not os.path.isfile(path):
        err(f"File not found: {path}")
        return []

    ok(f"File found: {path}")
    time.sleep(0.3)

    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            lines = [
                line.strip()
                for line in f
                if line.strip() and not line.strip().startswith("#")
            ]
        time.sleep(0.2)
        ok(f"{len(lines)} payload(s) loaded")
        return lines
    except Exception as e:
        err(f"Cannot read file: {e}")
        return []


def load_from_paste():
    info("Paste payloads (one per line). Empty line to finish:")
    print()
    payloads = []
    while True:
        try:
            n = len(payloads) + 1
            line = input(f"  {C.DGRAY}{n:>3} │{C.R} ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not line:
            break
        payloads.append(line)
    return payloads

