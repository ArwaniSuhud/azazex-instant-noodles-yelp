#!/usr/bin/env python3
"""Write a one-line Yelp review from the instant noodles' point of view."""

import os

ENTRY = (
    "★★☆☆☆ Third packet this week, boiled at 2:07am instead of sleeping "
    "before a 9am deadline. Would not return — except I'm clearly the only "
    "plan you'll actually finish tonight."
)


def validate_entry(text: str) -> str:
    """Return text unchanged if it satisfies the one-line entry rules.

    Raises ValueError with a clear message when the text is empty,
    contains an embedded newline, or exceeds the 199-character limit,
    so a bad edit fails loudly instead of writing an invalid entry.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    if len(text) > 199:
        raise ValueError(f"entry is {len(text)} characters; limit is 199")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    os.umask(0o022)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
