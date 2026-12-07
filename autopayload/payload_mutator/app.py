from __future__ import annotations

import os
import time

from .engines import XSSMutator, SQLMutator
from .inputs import load_from_file, load_from_paste
from .reports import resolve_reports_dir, export_txt, export_json, export_html
from .ui import (
    clear, banner, ask_engine, ask_input_mode, ask_export_mode,
    info, err, ok, warn, progress_line, show_summary, C,
)

def main():
    clear()
    banner()

    engine_choice = ask_engine()
    if engine_choice == "0":
        print(f"\n  {C.DGRAY}bye.{C.R}\n")
        return

    if engine_choice == "2":
        mutator = SQLMutator()
    else:
        mutator = XSSMutator()

    print()
    info(f"Engine: {mutator.name}   ·   {len(mutator.techniques)} techniques")

    mode = ask_input_mode()
    if mode == "0":
        return

    if mode == "2":
        base_payloads = load_from_file()
    else:
        base_payloads = load_from_paste()

    if not base_payloads:
        err("No payloads provided. Exiting.")
        return

    print()
    info(f"Generating  ·  {mutator.name}  ·  {len(base_payloads)} base payloads")
    info(f"applying {len(mutator.techniques)} techniques + 2-way combinations per payload...")
    print()

    data = {}
    t0 = time.time()
    for idx, base in enumerate(base_payloads, 1):
        variants = mutator.generate_all(base)
        combos = mutator.generate_combinations(base, depth=2)
        variants.update(combos)
        data[base] = variants
        progress_line(idx, len(base_payloads), base, len(variants))

    elapsed = time.time() - t0
    total = sum(len(v) for v in data.values())

    print()
    ok(f"Done in {elapsed:.2f}s  ·  {total} variants generated")

    export_mode = ask_export_mode()
    if export_mode == "0":
        warn("Export skipped.")
        return

    reports_dir = resolve_reports_dir()
    if not reports_dir:
        err("Cannot find a writable directory for reports!")
        return

    stamp = int(time.time())
    prefix = mutator.name.lower()
    exports = []

    if export_mode in ("1", "4"):
        p = os.path.join(reports_dir, f"{prefix}_{stamp}.txt")
        if export_txt(data, p, mutator.name):
            exports.append(("TXT", p))

    if export_mode in ("2", "4"):
        p = os.path.join(reports_dir, f"{prefix}_{stamp}.json")
        if export_json(data, p, mutator.name):
            exports.append(("JSON", p))

    if export_mode in ("3", "4"):
        p = os.path.join(reports_dir, f"{prefix}_{stamp}.html")
        if export_html(data, p, mutator.name):
            exports.append(("HTML", p))

    show_summary(
        engine=mutator.name,
        elapsed=elapsed,
        total_base=len(data),
        total_variants=total,
        exports=exports,
    )

