"""Validation helpers."""

from __future__ import annotations

import re

_IBAN_RE = re.compile(r"^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$")


def validate_iban(iban: object) -> bool:
    """Return True if `iban` has a valid IBAN shape and mod-97 checksum.

    Spaces are ignored and letters may be lower case.
    """
    if not isinstance(iban, str):
        return False
    s = iban.replace(" ", "").upper()
    if not _IBAN_RE.match(s):
        return False
    rearranged = s[4:] + s[:4]
    digits = "".join(str(int(ch, 36)) for ch in rearranged)
    return int(digits) % 97 == 1
