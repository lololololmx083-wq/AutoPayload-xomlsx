#!/usr/bin/env python3
"""Launch the Payload Mutator Engine."""
import sys

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

from payload_mutator.app import main

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        from payload_mutator.ui import C
        print(f"\n  {C.RED}✖ interrupted.{C.R}\n")
    print()
    from payload_mutator.ui import C
    print(f"{C.GREEN}  github -> lololololmx083-wq{C.R}")
    print(f"{C.GREEN}  Telegram -> t.me/xomlsx{C.R}")
