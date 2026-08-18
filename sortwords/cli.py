"""Command line interface for sortwords."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .core import sort_text


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sortwords",
        description="Sort words by length then alphabetically.",
    )
    parser.add_argument("path", type=Path, help="UTF-8 text file to read")
    parser.add_argument("--reverse", action="store_true", help="sort longest first")
    parser.add_argument("--unique", action="store_true", help="drop duplicate words")
    parser.add_argument(
        "--min-length",
        type=int,
        default=0,
        metavar="N",
        help="ignore words shorter than N",
    )
    return parser


def dedupe(words):
    """Keep the first occurrence of each word."""
    seen = set()
    result = []
    for word in words:
        if word not in seen:
            seen.add(word)
            result.append(word)
    return result


def run(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.min_length < 0:
        parser.error("--min-length must be zero or greater")
    try:
        text = args.path.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"sortwords: {exc}", file=sys.stderr)
        return 2
    words = sort_text(text, reverse=args.reverse)
    if args.unique:
        words = dedupe(words)
    words = [word for word in words if len(word) >= args.min_length]
    for word in words:
        print(word)
    return 0


def main():
    raise SystemExit(run())


if __name__ == "__main__":
    main()
