import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.repository.file_analyzer import FileAnalyzer
from src.repository.code_analyzer import PythonCodeAnalyzer


class AnalyzerTests(unittest.TestCase):

    def test_metadata(self):

        with TemporaryDirectory() as directory:

            path = Path(directory) / "sample.py"

            path.write_text(
                "x = 1\n\nprint(x)\n",
                encoding="utf-8"
            )

            result = FileAnalyzer(path).analyze()

            self.assertEqual(
                result["language"],
                "Python"
            )

            self.assertEqual(
                result["total_lines"],
                3
            )

            self.assertEqual(
                result["non_empty_lines"],
                2
            )

    def test_ast(self):

        with TemporaryDirectory() as directory:

            path = Path(directory) / "sample.py"

            path.write_text(
                "import os\n"
                "class Demo:\n"
                "    def run(self):\n"
                "        pass\n",
                encoding="utf-8"
            )

            result = PythonCodeAnalyzer(path).analyze()

            self.assertEqual(
                result["status"],
                "ok"
            )

            self.assertEqual(
                result["functions"][0]["name"],
                "run"
            )

            self.assertEqual(
                result["classes"][0]["name"],
                "Demo"
            )

            self.assertIn(
                "os",
                result["imports"]
            )

    def test_invalid_syntax(self):

        with TemporaryDirectory() as directory:

            path = Path(directory) / "bad.py"

            path.write_text(
                "def broken(:\n",
                encoding="utf-8"
            )

            result = PythonCodeAnalyzer(path).analyze()

            self.assertEqual(
                result["status"],
                "error"
            )