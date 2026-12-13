#!/usr/bin/env python3
"""A tired wallet leaves a Yelp-style review of its owner."""

import os


ENTRY = (
    "★★☆☆☆ Would not be carried again: 2:47 a.m. karaoke-mic checkout, "
    "three forgotten trials renewing monthly, receipts stuffed in every "
    "slot — and somehow I'm empty by Friday."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
