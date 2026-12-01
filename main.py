#!/usr/bin/env python3
"""Placard from 3026 — make.fun bounty entry.

Writes a single-sentence museum wall card, dated 3026, explaining an
ordinary 2026 household object to future archaeologists, to
/output/entry.txt. Standard library only; no network; deterministic.
"""

from pathlib import Path

TEXT = (
    "This microwave oven heated meals by bombarding them with invisible "
    "waves on a rotating glass plate, then announced the result with a "
    "beep its owners ignored for exactly as long as it took the food to "
    "go cold again."
)


def validate(text: str) -> None:
    """Enforce the competition gate before writing: 1-280 characters,
    not only whitespace, and a single sentence."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-280")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    validate(TEXT)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
