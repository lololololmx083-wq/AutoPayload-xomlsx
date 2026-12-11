"""PayloadEngine (layer chaining) + EncoderMutator (3rd engine)."""
from __future__ import annotations
import itertools

from .encoders import ENCODERS


class PayloadEngine:
    """Apply a chain of encoders in order."""

    def __init__(self, layers=None, include_original=True, dedupe=True):
        self.layers = layers or ["double_url"]
        self.include_original = include_original
        self.dedupe = dedupe
        for name in self.layers:
            if name not in ENCODERS:
                raise ValueError(
                    f"Unknown encoder: {name!r}. Available: {list(ENCODERS)}"
                )

    def apply(self, payload: str) -> str:
        out = payload
        for name in self.layers:
            out = ENCODERS[name](out)
        return out

    def generate(self, base_payloads) -> list:
        results = list(base_payloads) if self.include_original else []
        results += [self.apply(p) for p in base_payloads]
        if self.dedupe:
            results = list(dict.fromkeys(results))
        return results

    def describe(self) -> str:
        return " -> ".join(self.layers) if self.layers else "none"


class EncoderMutator:
    """Third engine: encoding only + layer chaining."""
    name = "ENCODE"

    def __init__(self):
        # 7 single-layer techniques
        self.techniques = {
            "url":        ENCODERS["url"],
            "double_url": ENCODERS["double_url"],
            "triple_url": ENCODERS["triple_url"],
            "unicode":    ENCODERS["unicode"],
            "html":       ENCODERS["html"],
            "hex":        ENCODERS["hex"],
            "mixed_case": ENCODERS["mixed_case"],
        }

        # 5 ready-made chains
        self.chain_techniques = {
            "url->unicode":        ["url", "unicode"],
            "url->hex":            ["url", "hex"],
            "double_url->unicode": ["double_url", "unicode"],
            "url->double_url":     ["url", "double_url"],
            "mixed->url":          ["mixed_case", "url"],
        }

    def _apply_chain(self, payload, layers):
        return PayloadEngine(layers=layers, include_original=False).apply(payload)

    def generate_all(self, payload):
        results = {}

        for name, fn in self.techniques.items():
            try:
                v = fn(payload)
                if v and v != payload:
                    results[name] = v
            except Exception:
                pass

        for name, layers in self.chain_techniques.items():
            try:
                v = self._apply_chain(payload, layers)
                if v and v != payload:
                    results[name] = v
            except Exception:
                pass

        return results

    def generate_combinations(self, payload, depth=2):
        """Combine two techniques from `techniques` (same as other engines)."""
        results = {}
        for combo in itertools.combinations(self.techniques.keys(), depth):
            current = payload
            try:
                for n in combo:
                    current = self.techniques[n](current)
                if current != payload:
                    results["->".join(combo)] = current
            except Exception:
                continue
        return results