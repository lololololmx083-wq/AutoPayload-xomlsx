from __future__ import annotations

import os
import sys
import time

from .engines import N_XSS_TECHNIQUES, N_SQL_TECHNIQUES, N_ENCODE_TECHNIQUES
from .reports import file_size

TYPE_DELAY = 0.030
ASK_DELAY = 0.100

BANNER_ART = [
    "  ▄▄▄▄▄▄      ▄▄     ▄▄▄       ▄▄▄       ▄▄▄▄       ▄▄      ▄▄▄▄▄▄   ",
    " █▀██▀▀▀█▄  ▄█▀▀█▄  █▀██  ██  ▀██▀     ▄█▀▀████▄  ▄█▀▀█▄   █▀██▀▀██  ",
    "   ██▄▄▄█▀  ██  ██    ██  ██   ██      ██    ██   ██  ██     ██   ██ ",
    "   ██▀▀▀    ██▀▀██    ██  ██   ██      ██    ██   ██▀▀██     ██   ██ ",
    " ▄ ██     ▄ ██  ██    ██  ██   ██      ██    ██ ▄ ██  ██   ▄ ██   ██ ",
    " ▀██▀     ▀██▀  ▀█▄█  ▀█████▄ ████████  ▀████▀  ▀██▀  ▀█▄█ ▀██▀███▀  ",
    "                      ▄   ██                                         ",
    "                      ▀████▀                                         ",
]


class C:
    R = "\033[0m"
    B = "\033[1m"
    D = "\033[2m"
    RED     = "\033[38;5;203m"
    GREEN   = "\033[38;5;114m"
    YELLOW  = "\033[38;5;221m"
    CYAN    = "\033[38;5;81m"
    MAGENTA = "\033[38;5;213m"
    BLUE    = "\033[38;5;111m"
    WHITE   = "\033[38;5;255m"
    GRAY    = "\033[38;5;244m"
    DGRAY   = "\033[38;5;238m"
    ELECTRIC_BLUE = "\033[38;5;33m"
    OLIVE = "\033[38;5;100m"


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def typewriter(text, delay=None):
    if delay is None:
        delay = TYPE_DELAY
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)


def info(msg):
    sys.stdout.write(f"  {C.CYAN}ℹ{C.R}  ")
    sys.stdout.flush()
    typewriter(msg)
    print()


def ok(msg):
    sys.stdout.write(f"  {C.GREEN}✔{C.R}  ")
    sys.stdout.flush()
    typewriter(msg)
    print()


def warn(msg):
    sys.stdout.write(f"  {C.YELLOW}⚠{C.R}  ")
    sys.stdout.flush()
    typewriter(msg)
    print()


def err(msg):
    sys.stdout.write(f"  {C.RED}✖{C.R}  ")
    sys.stdout.flush()
    typewriter(msg)
    print()


def banner():
    print()
    max_len = max(len(l) for l in BANNER_ART)
    for line in BANNER_ART:
        print(f"{C.RED}{line.ljust(max_len)}{C.R}")
    print()
    inner = 62
    print(f"  {C.CYAN}{C.B}╭{'─' * inner}╮{C.R}")

    title = "✦  AutoPayload · XSS + SQL  ✦"
    pad = inner - len(title)
    lp = pad // 2
    rp = pad - lp
    print(f"  {C.CYAN}{C.B}│{C.R}{' ' * lp}{C.WHITE}{C.B}{title}{C.R}{' ' * rp}{C.CYAN}{C.B}│{C.R}")

    sub = f"XSS {N_XSS_TECHNIQUES}  ·  SQL {N_SQL_TECHNIQUES}  ·  ENC {N_ENCODE_TECHNIQUES}  ·  2026"
    pad = inner - len(sub)
    lp = pad // 2
    rp = pad - lp
    print(f"  {C.CYAN}{C.B}│{C.R}{' ' * lp}{C.GRAY}{sub}{C.R}{' ' * rp}{C.CYAN}{C.B}│{C.R}")

    print(f"  {C.CYAN}{C.B}╰{'─' * inner}╯{C.R}")
    print()


def ask(prompt, default="", color=C.YELLOW):
    try:
        sys.stdout.write(f"  {color}▸{C.R}  ")
        sys.stdout.flush()
        for ch in prompt:
            sys.stdout.write(f"{C.WHITE}{ch}{C.R}")
            sys.stdout.flush()
            time.sleep(ASK_DELAY)
        if default:
            sys.stdout.write(f" {C.DGRAY}[{default}]{C.R}")
        sys.stdout.write(f"  {C.DGRAY}›{C.R} ")
        sys.stdout.flush()
        ans = input().strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return default
    return ans or default


def menu_box(title, options, width=64):
    inner = width - 2

    print(f"  {C.DGRAY}╭{'─' * inner}╮{C.R}")

    title_trunc = title[:inner - 2] if len(title) > inner - 2 else title
    pad = inner - len(title_trunc)
    lp = pad // 2
    rp = pad - lp
    print(f"  {C.DGRAY}│{C.R}{' ' * lp}{C.CYAN}{C.B}{title_trunc}{C.R}{' ' * rp}{C.DGRAY}│{C.R}")

    print(f"  {C.DGRAY}├{'─' * inner}┤{C.R}")

    if not options:
        print(f"  {C.DGRAY}╰{'─' * inner}╯{C.R}")
        print()
        return

    max_key = max(len(f"[{k}]") for k, _, _, _ in options)
    max_label = max(len(label) for _, label, _, _ in options)

    avail = inner - max_key - max_label - 4

    for key, label, hint, color in options:
        key_str = f"[{key}]".ljust(max_key)
        label_str = label.ljust(max_label)
        hint_str = hint or ""

        if len(hint_str) > avail - 1:
            max_hint = avail - 1
            if max_hint > 3:
                hint_str = hint_str[:max_hint - 3] + "..."
            else:
                hint_str = ""

        gap = avail - len(hint_str)
        if gap < 1:
            gap = 1

        print(
            f"  {C.DGRAY}│{C.R}"
            f" {color}{C.B}{key_str}{C.R}"
            f"  {C.WHITE}{label_str}{C.R}"
            f"{' ' * gap}"
            f"{C.DGRAY}{hint_str}{C.R}"
            f" {C.DGRAY}│{C.R}"
        )

    print(f"  {C.DGRAY}╰{'─' * inner}╯{C.R}")
    print()


def ask_engine():
    print()
    menu_box("MODE", [
        ("1", "Payloads", "17 classic techniques  ·  XSS + SQL",                      C.MAGENTA),
        ("2", "ENCODE",   f"layer encoder chain   ·  {N_ENCODE_TECHNIQUES} techniques", C.GREEN),
        ("3", "Mix",      "Payloads + ENCODE combined",                                 C.YELLOW),
        ("0", "Exit",     "quit program",                                               C.RED),
    ])
    return ask("choice", "1")


def ask_input_mode():
    print()
    menu_box("INPUT", [
        ("1", "Paste",  "type payloads manually", C.CYAN),
        ("2", "File",   "load from .txt file",    C.CYAN),
        ("0", "Cancel", "back to engine menu",    C.RED),
    ])
    return ask("choice", "1")


def ask_export_mode():
    print()
    menu_box("EXPORT", [
        ("1", "TXT",   "plain text",          C.YELLOW),
        ("2", "JSON",  "structured data",     C.YELLOW),
        ("3", "HTML",  "beautiful report",    C.GREEN),
        ("4", "ALL",   "txt + json + html",   C.GREEN),
        ("0", "Skip",  "no export",           C.RED),
    ])
    return ask("choice", "4")


def progress_line(idx, total, base, count):
    preview = base if len(base) <= 38 else base[:35] + "..."
    pct = idx / total
    bar_len = 20
    filled = int(bar_len * pct)
    bar = f"{C.GREEN}{'█' * filled}{C.DGRAY}{'░' * (bar_len - filled)}{C.R}"
    count_color = C.GREEN if count > 20 else C.YELLOW
    print(
        f"  {C.DGRAY}[{idx:>{len(str(total))}}/{total}]{C.R} "
        f"{bar} "
        f"{C.WHITE}{preview:<40}{C.R} "
        f"{C.DGRAY}->{C.R} {count_color}{C.B}{count:>3}{C.R} {C.DGRAY}variants{C.R}"
    )


def show_summary(engine, elapsed, total_base, total_variants, exports):
    print()
    inner = 62
    print(f"  {C.GREEN}{C.B}╭{'─' * inner}╮{C.R}")

    title = "MUTATION COMPLETE"
    pad = inner - len(title)
    lp = pad // 2
    rp = pad - lp
    print(f"  {C.GREEN}{C.B}│{C.R}{' ' * lp}{C.WHITE}{C.B}{title}{C.R}{' ' * rp}{C.GREEN}{C.B}│{C.R}")

    print(f"  {C.GREEN}{C.B}├{'─' * inner}┤{C.R}")

    rows = [
        ("Engine",         engine),
        ("Time",           f"{elapsed:.2f}s"),
        ("Base payloads",  str(total_base)),
        ("Total variants", str(total_variants)),
    ]

    for k, v in rows:
        k_str = k.ljust(16)
        v_str = str(v)
        if len(v_str) > 43:
            v_str = v_str[:40] + "..."
        pad = 43 - len(v_str)
        print(
            f"  {C.GREEN}{C.B}│{C.R}"
            f" {C.GRAY}{k_str}{C.R}"
            f" {C.WHITE}{v_str}{C.R}"
            f"{' ' * pad}"
            f" {C.GREEN}{C.B}│{C.R}"
        )

    if exports:
        print(f"  {C.GREEN}{C.B}├{'─' * inner}┤{C.R}")

        header = "Output files:"
        header_pad = inner - len(header) - 2
        print(
            f"  {C.GREEN}{C.B}│{C.R}"
            f" {C.GRAY}{header}{C.R}"
            f"{' ' * header_pad}"
            f" {C.GREEN}{C.B}│{C.R}"
        )

        for label, path in exports:
            size = file_size(path)
            short = os.path.basename(path)
            short_field = 40
            if len(short) > short_field:
                short = short[:short_field - 3] + "..."
            short_padded = short.ljust(short_field)
            label_padded = label.ljust(6)
            size_padded = size.rjust(8)

            extra = inner - 58
            print(
                f"  {C.GREEN}{C.B}│{C.R}"
                f" {C.CYAN}{label_padded}{C.R}"
                f" {C.WHITE}{short_padded}{C.R}"
                f" {C.DGRAY}{size_padded}{C.R}"
                f"{' ' * extra}"
                f" {C.GREEN}{C.B}│{C.R}"
            )

    print(f"  {C.GREEN}{C.B}╰{'─' * inner}╯{C.R}")
    print()