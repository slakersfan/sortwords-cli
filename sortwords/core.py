"""Tokenizing and sorting helpers."""

import re

WORD_PATTERN = re.compile(r"[A-Za-z0-9']+")


def tokenize(text):
    """Return every word-like token in text."""
    return WORD_PATTERN.findall(text)


def sort_words(words, reverse=False):
    """Sort by length, then alphabetically; preserve ties when equal."""
    return sorted(words, key=lambda word: (len(word), word), reverse=reverse)


def sort_text(text, reverse=False):
    """Tokenize text and return the sorted words."""
    return sort_words(tokenize(text), reverse=reverse)
