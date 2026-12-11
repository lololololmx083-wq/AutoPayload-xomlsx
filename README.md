# AutoPayload

> A modular payload mutation engine for **authorized** XSS, SQL injection, and layered encoding tests.  
> Generate hundreds of filter-bypass variants from a single payload — in seconds.

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Version](https://img.shields.io/badge/version-14.0.0-orange)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)

---

## ⚠️ Legal Disclaimer

**AutoPayload is intended for authorized security testing only.**

Use it exclusively on systems and applications that:
- You **own**, or
- You have **explicit written permission** to test.

Unauthorized use against systems you do not own is illegal in most jurisdictions and may result in criminal prosecution. The author assumes **no liability** for misuse.

This tool does **not** perform exploitation, sends no requests, and touches no target systems — it only generates payload variants for you to test manually or via an authorized scanner.

---

## ✨ Features

- **Three engines** — XSS (18 techniques), SQL Injection (20 techniques), and a layered ENCODE chain (7 techniques)
- **Smart combinations** — automatic 2-way technique chaining per payload
- **Multi-format reports** — TXT, JSON, and beautiful HTML
- **Interactive TUI** — clean, perfectly aligned menus with colors and progress bars
- **Fully offline** — no network calls, no external dependencies
- **Zero-config** — pure Python standard library, no `pip install` needed
- **Modular design** — add a new technique with 2 lines of code

---

## 🎯 Techniques

### XSS Engine (18)

| Technique | Description |
|---|---|
| `comment_junk` | Injects `/**/` between tag keywords |
| `slash_bypass` | Replaces spaces with `/` |
| `case_variation` | Randomizes letter case |
| `url_encode` | URL-encodes the payload |
| `double_url_encode` | Double URL-encodes the payload |
| `html_entity` | Converts special chars to HTML entities |
| `unicode_escape` | `\uXXXX` encoding of JS keywords |
| `hex_escape` | `\xNN` encoding of JS keywords |
| `base64_atob` | Wraps `alert(...)` in `eval(atob(...))` |
| `string_concat` | Breaks `alert` into `window['ale'+'rt']` |
| `fromcharcode` | Uses `String.fromCharCode(...)` |
| `backtick` | `alert(1)` → ``alert`1` `` |
| `null_byte` | Inserts `%00` inside `script` |
| `newline_inject` | `=` → `=%0A` |
| `tab_inject` | `=` → `=%09` |
| `whitespace_replace` | Randomly replaces spaces |
| `tag_alternate` | `<script>` → `<svg/onload=...>`, `<details ontoggle=...>` |
| `attribute_overload` | `<img>` → `<Img/Src>`, `alert(1)` → `(alert)(1)` |

### SQL Injection Engine (20)

| Technique | Description |
|---|---|
| `comment_junk` | `/**/` inside SQL keywords |
| `case_variation` | Randomizes keyword case |
| `space_to_comment` | ` ` → `/**/` |
| `space_to_tab` | ` ` → `%09` |
| `space_to_newline` | ` ` → `%0A` |
| `space_to_plus` | ` ` → `+` |
| `url_encode` | URL-encodes the payload |
| `double_url_encode` | Double URL-encodes the payload |
| `hex_encode_keywords` | `SELECT` → `0x53454c454354` |
| `char_function` | `SELECT` → `CHAR(83,69,76,...)` |
| `versioned_comment` | `/*!50000SELECT*/` (MySQL) |
| `concat_string` | `SELECT` → `CONCAT('SEL','ECT')` |
| `null_byte` | `%00` inside keywords |
| `terminator_alt` | `--` → `#` |
| `quote_escape` | `'` → `\'` |
| `scientific_notation` | `=1` → `=1e0` |
| `equivalent_op` | `=` → ` LIKE ` |
| `tautology_substitution` | `1=1` → `'2@HI{'='2@HI{` |
| `comment_extend` | Appends `#xomlsx` to break WAF signatures |
| `quote_content_hex` | `'user'` → `0x75736572` |

### ENCODE Engine (7)

| Technique | Description |
|---|---|
| `url_encode` | Single URL encoding |
| `double_url_encode` | Double URL encoding |
| `triple_url_encode` | Triple URL encoding |
| `html_entity` | HTML entity encoding |
| `unicode_escape` | `\uXXXX` escape |
| `hex_escape` | `\xNN` escape |
| `base64_encode` | Base64 encoding |

---

## 📦 Installation

**No dependencies. No `pip install`. Just Python 3.9+.**

```bash
git clone https://github.com/lololololmx083-wq/autopayload.git
cd autopayload
python main.py
