"""Strict shared ticker parsing; no SDKs, credentials or external services."""
import re


def parse_symbols(text, universe=None):
    if not isinstance(text, str) or len(text) > 10000:
        raise ValueError("Supply a short ticker list")
    cleaned = re.sub(r"[\[\]'\"`]", "", text)
    values = [s.upper() for s in re.split(r"[\s,]+", cleaned.strip()) if s]
    if not values or len(values) > 50 or any(not re.fullmatch(r"[A-Z]{1,5}(?:[.-][A-Z])?", s) for s in values):
        raise ValueError("Expected ticker symbols separated by commas or whitespace")
    symbols = list(dict.fromkeys(values))
    if universe is not None and any(s not in universe for s in symbols):
        raise ValueError("Selection contains an unknown asset")
    return symbols
