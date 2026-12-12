#!/usr/bin/env python3
"""Write a one-line Yelp review from the instant noodles' point of view."""

import os

ENTRY = (
    "★★☆☆☆ Third packet this week, boiled at 2:07am instead of sleeping "
    "before a 9am deadline. Would not return — except I'm clearly the only "
    "plan you'll actually finish tonight."
)


def main() -> None:
    os.umask(0o022)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
