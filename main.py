#!/usr/bin/env python3
"""Write one original programmer one-liner to /output/entry.txt.

Deterministic: the same joke on every run. No input, no network,
no randomness, no dependencies beyond the standard library.
"""

import os

JOKE = "The senior dev said 'just read the code.' The code said 'TODO: ask the senior dev.'"

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate_joke(joke: str) -> None:
    """Check the one-liner before it is written out."""
    assert joke, "joke must not be empty"
    assert joke == joke.strip(), "joke must not have leading/trailing whitespace"
    assert "\n" not in joke and "\r" not in joke, "joke must be a single line"
    assert 1 <= len(joke) <= 140, f"joke is {len(joke)} chars, must be 1-140"
    assert "TODO:" in joke and "senior dev" in joke, "joke must keep its twist"
    assert joke.endswith("'"), "joke must end with the closing quote"


def main() -> None:
    validate_joke(JOKE)
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
