import unittest

from sortwords.core import sort_text, sort_words, tokenize


class TokenizeTest(unittest.TestCase):
    def test_splits_punctuation(self):
        self.assertEqual(tokenize("Host web1, User deploy."), ["Host", "web1", "User", "deploy"])

    def test_keeps_apostrophes(self):
        self.assertEqual(tokenize("don't stop"), ["don't", "stop"])

    def test_empty_text(self):
        self.assertEqual(tokenize(""), [])


class SortWordsTest(unittest.TestCase):
    def test_length_then_alpha(self):
        self.assertEqual(sort_words(["deploy", "Host", "web1", "User"]), ["Host", "User", "web1", "deploy"])

    def test_reverse_order(self):
        self.assertEqual(sort_words(["aa", "b", "ccc"], reverse=True), ["ccc", "aa", "b"])

    def test_empty_list(self):
        self.assertEqual(sort_words([]), [])


class ReverseSortTextTest(unittest.TestCase):
    def test_reverse_mixed_lengths(self):
        self.assertEqual(
            sort_text("Host web1 User deploy HostName", reverse=True),
            ["HostName", "deploy", "web1", "User", "Host"],
        )

    def test_reverse_empty(self):
        self.assertEqual(sort_text("", reverse=True), [])


class SortTextTest(unittest.TestCase):
    def test_end_to_end(self):
        self.assertEqual(sort_text("Host web1 User deploy"), ["Host", "User", "web1", "deploy"])
