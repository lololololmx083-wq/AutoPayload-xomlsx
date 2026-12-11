from __future__ import annotations

import json
import os
from datetime import datetime

def resolve_reports_dir():
    candidates = []
    try:
        candidates.append(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "reports"))
    except Exception:
        pass
    try:
        candidates.append(os.path.join(os.getcwd(), "reports"))
    except Exception:
        pass
    try:
        candidates.append(os.path.join(os.path.expanduser("~"), "payload_reports"))
    except Exception:
        pass
    try:
        import tempfile
        candidates.append(os.path.join(tempfile.gettempdir(), "payload_reports"))
    except Exception:
        pass

    for path in candidates:
        try:
            os.makedirs(path, exist_ok=True)
            test_file = os.path.join(path, ".write_test")
            with open(test_file, "w", encoding="utf-8") as f:
                f.write("ok")
            os.remove(test_file)
            return path
        except (PermissionError, OSError):
            continue
    return ""


def _safe_html(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def export_txt(data, path, engine_name):
    total = sum(len(v) for v in data.values())
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write("=" * 72 + "\n")
            f.write(f"  {engine_name} PAYLOAD MUTATION REPORT\n")
            f.write(f"  Generated : {datetime.now().isoformat()}\n")
            f.write(f"  Engine    : {engine_name}\n")
            f.write(f"  Base      : {len(data)}\n")
            f.write(f"  Variants  : {total}\n")
            f.write("=" * 72 + "\n\n")
            for idx, (base, variants) in enumerate(data.items(), 1):
                f.write(f"\n{'=' * 72}\n")
                f.write(f"[BASE {idx}] {base}\n")
                f.write(f"Total variants: {len(variants)}\n")
                f.write(f"{'-' * 72}\n\n")
                for i, (tech, payload) in enumerate(variants.items(), 1):
                    f.write(f"  [{i:>3}] {tech}\n")
                    f.write(f"        {payload}\n\n")
        return True
    except Exception as e:
        from .ui import err
        err(f"TXT export failed: {e}")
        return False


def export_json(data, path, engine_name):
    out = {
        "engine": engine_name,
        "generated": datetime.now().isoformat(),
        "total_base": len(data),
        "total_variants": sum(len(v) for v in data.values()),
        "payloads": data,
    }
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2, ensure_ascii=False)
        return True
    except Exception as e:
        from .ui import err
        err(f"JSON export failed: {e}")
        return False


def export_html(data, path, engine_name):
    total = sum(len(v) for v in data.values())
    accent = "#ff7bff" if engine_name == "XSS" else "#58a6ff"
    accent2 = "#ff5cad" if engine_name == "XSS" else "#79c0ff"

    rows = []
    for idx, (base, variants) in enumerate(data.items(), 1):
        rows.append(
            f'<tr class="base"><td colspan="3">'
            f'<span class="badge">BASE {idx}</span> '
            f'<code>{_safe_html(base)}</code> '
            f'<span class="count">{len(variants)} variants</span>'
            f'</td></tr>'
        )
        for i, (tech, payload) in enumerate(variants.items(), 1):
            rows.append(
                f'<tr>'
                f'<td class="num">{i}</td>'
                f'<td class="tech">{_safe_html(tech)}</td>'
                f'<td class="payload"><code>{_safe_html(payload)}</code></td>'
                f'</tr>'
            )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{engine_name} Payload Mutator — Report</title>
<style>
  body {{ font-family: ui-monospace, monospace; background: #0a0e14; color: #e6edf3; margin: 0; padding: 40px; }}
  h1 {{ color: {accent}; }}
  .meta {{ color: #7d8590; margin-bottom: 30px; line-height: 1.8; }}
  table {{ border-collapse: collapse; width: 100%; background: #131820; border-radius: 12px; overflow: hidden; border: 1px solid #21262d; }}
  th, td {{ padding: 12px 16px; text-align: left; border-bottom: 1px solid #21262d; font-size: 13px; }}
  th {{ background: rgba(255,255,255,0.04); color: {accent}; }}
  tr:last-child td {{ border-bottom: none; }}
  tr.base td {{ background: rgba(255,255,255,0.03); padding: 16px; }}
  .badge {{ background: {accent2}; color: #0a0e14; padding: 3px 10px; border-radius: 6px; font-size: 11px; font-weight: bold; margin-right: 8px; }}
  .count {{ color: #7d8590; font-size: 12px; margin-left: 12px; }}
  td.num {{ color: #7d8590; width: 50px; }}
  td.tech {{ color: {accent2}; font-weight: bold; width: 240px; }}
  td.payload code {{ background: rgba(255,255,255,0.04); border: 1px solid #21262d; padding: 3px 8px; border-radius: 4px; color: #ffa657; font-size: 12px; word-break: break-all; }}
</style>
</head>
<body>
  <h1>{engine_name} Payload Mutator — Report</h1>
  <div class="meta">
    <b>Engine:</b> {engine_name}<br>
    <b>Generated:</b> {datetime.now().strftime('%Y-%m-%d at %H:%M:%S')}<br>
    <b>Base payloads:</b> {len(data)} | <b>Total variants:</b> {total}
  </div>
  <table>
    <thead><tr><th>#</th><th>Technique</th><th>Payload</th></tr></thead>
    <tbody>{''.join(rows)}</tbody>
  </table>
</body>
</html>"""
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)
        return True
    except Exception as e:
        from .ui import err
        err(f"HTML export failed: {e}")
        return False


def file_size(path):
    try:
        size = os.path.getsize(path)
        if size < 1024:
            return f"{size} B"
        if size < 1024 * 1024:
            return f"{size / 1024:.1f} KB"
        return f"{size / (1024*1024):.1f} MB"
    except Exception:
        return "?"

