import json
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "scripts", "scan_project.py")


def scan(root):
    out = subprocess.run([sys.executable, SCRIPT, root], capture_output=True, text=True, encoding="utf-8")
    assert out.returncode == 0, out.stderr
    return out.stdout


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


class ScanProjectTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def test_notebook_code_lines_counted_in_languages(self):
        nb = {"cells": [
            {"cell_type": "code", "source": ["a = 1\n", "b = 2\n"], "outputs": [{"text": "x"}]},
            {"cell_type": "markdown", "source": ["# t\n"]},
            {"cell_type": "code", "source": ["print(a)\n"], "outputs": []},
        ]}
        write(self.root, "nb/a.ipynb", json.dumps(nb))
        out = scan(self.root)
        self.assertIn("- Jupyter Notebook: 1 files, 3 lines", out)
        self.assertIn("nb/a.ipynb: 3 cells, 2 code, 1 with output", out)

    def test_tests_in_subfolders_detected(self):
        write(self.root, "src/app.py", "x = 1\n")
        write(self.root, "tests/unit/check_app.py", "assert True\n")
        write(self.root, "src/app_test.py", "assert True\n")
        out = scan(self.root)
        self.assertIn("## Test files (2)", out)

    def test_no_git_history_reported(self):
        write(self.root, "main.py", "print(1)\n")
        out = scan(self.root)
        self.assertIn("(no git history found)", out)

    def test_nested_repo_warning(self):
        write(self.root, "main.py", "print(1)\n")
        os.makedirs(os.path.join(self.root, "copy", ".git"))
        out = scan(self.root)
        self.assertIn("nested git repositories found", out)
        self.assertIn("> - copy", out)


if __name__ == "__main__":
    unittest.main()
