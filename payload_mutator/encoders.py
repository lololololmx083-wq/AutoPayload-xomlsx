"""Standalone encoders - single source of truth."""
from __future__ import annotations
from urllib.parse import quote


def url_encode(p: str) -> str:
    return quote(p, safe="")


def double_url_encode(p: str) -> str:
    return quote(quote(p, safe=""), safe="")


def triple_url_encode(p: str) -> str:
    return quote(quote(quote(p, safe=""), safe=""), safe="")


def unicode_encode(p: str) -> str:
    return "".join(f"\\u{ord(c):04x}" for c in p)


def html_entity_encode(p: str) -> str:
    return "".join(f"&#{ord(c)};" for c in p)


def hex_encode(p: str) -> str:
    return "".join(f"%{ord(c):02x}" for c in p)


def mixed_case(p: str) -> str:
    return "".join(c.upper() if i % 2 else c.lower() for i, c in enumerate(p))


ENCODERS = {
    "url":        url_encode,
    "double_url": double_url_encode,
    "triple_url": triple_url_encode,
    "unicode":    unicode_encode,
    "html":       html_entity_encode,
    "hex":        hex_encode,
    "mixed_case": mixed_case,
}