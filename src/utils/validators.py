"""Turn text input into the right type without crashing.

Owner: Nare. Everyone uses these for GUI and console input.
"""

from __future__ import annotations


def read_int(text: str) -> int | None:
    """Return the int, or None if the text is not a whole number."""
    raise NotImplementedError("read_int (Nare)")


def read_float(text: str) -> float | None:
    """Return the float, or None if the text is not a number."""
    raise NotImplementedError("read_float (Nare)")


def read_choice(text: str, options: list[str]) -> str | None:
    """Return the option if the text matches one, else None."""
    raise NotImplementedError("read_choice (Nare)")


def read_yes_no(text: str) -> bool | None:
    """'y'/'yes' -> True, 'n'/'no' -> False, anything else -> None."""
    raise NotImplementedError("read_yes_no (Nare)")
