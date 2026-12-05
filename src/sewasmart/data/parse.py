"""Turn raw mudah.my text fields into numbers."""

import re

import pandas as pd

_DIGITS = re.compile(r"\d+")


def parse_rent(text: str | None) -> float | None:
    """Convert 'RM 4 200 per month' to 4200.0.

    Returns None when the value is missing or has no digits.
    """
    if text is None or pd.isna(text):
        return None
    digits = "".join(_DIGITS.findall(str(text)))
    return float(digits) if digits else None


def parse_size(text: str | None) -> float | None:
    """Convert '1842 sq.ft.' (or '1,200 sq.ft.') to a number of square feet.

    Returns None when the value is missing or has no digits.
    """
    if text is None or pd.isna(text):
        return None
    match = _DIGITS.search(str(text).replace(",", ""))
    return float(match.group()) if match else None
