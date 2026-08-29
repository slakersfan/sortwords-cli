import io
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from sortwords.cli import run


class CliTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "words.txt"
        self.path.write_text("Host web1 User deploy Host\n", encoding="utf-8")

    def invoke(self, *args):
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = run([str(self.path), *args])
        return code, out.getvalue().splitlines(), err.getvalue()

    def test_default_order(self):
        code, lines, _ = self.invoke()
        self.assertEqual(code, 0)
        self.assertEqual(lines, ["Host", "Host", "User", "web1", "deploy"])

    def test_unique_flag(self):
        code, lines, _ = self.invoke("--unique")
        self.assertEqual(code, 0)
        self.assertEqual(lines, ["Host", "User", "web1", "deploy"])

    def test_min_length(self):
        code, lines, _ = self.invoke("--min-length", "5")
        self.assertEqual(code, 0)
        self.assertEqual(lines, ["deploy"])

    def test_missing_file(self):
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = run([str(Path(self.tmp.name) / "missing.txt")])
        self.assertEqual(code, 2)
        self.assertIn("sortwords:", err.getvalue())

    def test_negative_min_length(self):
        with self.assertRaises(SystemExit) as caught:
            self.invoke("--min-length", "-1")
        self.assertEqual(caught.exception.code, 2)
