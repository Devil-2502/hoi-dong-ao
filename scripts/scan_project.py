#!/usr/bin/env python3
"""Print a Markdown map of a student project so the committee knows where to look.

Usage: python scan_project.py <project-folder> [--depth 3]

Standard library only. Read-only: it never modifies the project.
"""
import argparse
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

SKIP_DIRS = {
    ".git", "node_modules", "__pycache__", ".venv", "venv", "env", ".idea", ".vscode",
    "build", "dist", "out", "target", ".dart_tool", ".gradle", ".next", "coverage",
    ".ipynb_checkpoints", "Pods", ".pytest_cache", ".mypy_cache", "bin", "obj",
}

LANG_BY_EXT = {
    ".py": "Python", ".js": "JavaScript", ".jsx": "JavaScript",
    ".ts": "TypeScript", ".tsx": "TypeScript", ".mjs": "JavaScript", ".cjs": "JavaScript", ".java": "Java", ".kt": "Kotlin", ".dart": "Dart",
    ".c": "C", ".h": "C/C++ header", ".cpp": "C++", ".cc": "C++", ".hpp": "C++", ".cs": "C#",
    ".go": "Go", ".rs": "Rust", ".php": "PHP", ".rb": "Ruby", ".swift": "Swift", ".m": "Objective-C/MATLAB",
    ".r": "R", ".sql": "SQL", ".html": "HTML", ".css": "CSS", ".scss": "SCSS", ".vue": "Vue",
    ".svelte": "Svelte", ".sh": "Shell", ".ps1": "PowerShell",
}

KEY_FILES = {
    "readme.md", "readme", "package.json", "requirements.txt", "pyproject.toml", "setup.py",
    "pubspec.yaml", "pom.xml", "build.gradle", "build.gradle.kts", "dockerfile",
    "docker-compose.yml", "docker-compose.yaml", "makefile", "cargo.toml", "go.mod",
    "composer.json", ".env.example", "tsconfig.json", "vite.config.ts", "angular.json",
}

DOC_EXTS = {".pdf", ".docx", ".doc", ".pptx", ".ppt", ".md", ".tex"}
TEST_NAME = re.compile(r"(^test_|_test\.|\.test\.|\.spec\.|Test\.java$|Tests?\.cs$)", re.I)
TEST_DIR = re.compile(r"(^|/)(tests?|__tests__|spec|e2e)/", re.I)
MARKER_PATTERN = re.compile(r"\b(TODO|FIXME|HACK|XXX)\b")
MAX_READ_BYTES = 2_000_000


def walk(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS and not d.startswith("."))
        for name in sorted(filenames):
            yield os.path.join(dirpath, name)


def count_lines(path):
    try:
        if os.path.getsize(path) > MAX_READ_BYTES:
            return 0, 0
        with open(path, "r", encoding="utf-8", errors="ignore") as fh:
            text = fh.read()
    except OSError:
        return 0, 0
    return text.count("\n") + 1, len(MARKER_PATTERN.findall(text))


def notebook_info(path):
    """Return (cells, code_cells, cells_with_output) for a .ipynb, or None if unreadable."""
    import json
    try:
        if os.path.getsize(path) > 50_000_000:
            return None
        with open(path, "r", encoding="utf-8") as fh:
            nb = json.load(fh)
    except (OSError, ValueError):
        return None
    cells = nb.get("cells", [])
    code = [c for c in cells if c.get("cell_type") == "code"]
    with_out = sum(1 for c in code if c.get("outputs"))
    src = lambda c: c.get("source", "") if isinstance(c.get("source"), str) else "".join(c.get("source", []))
    code_lines = sum(1 for c in code for line in src(c).splitlines() if line.strip())
    return len(cells), len(code), with_out, code_lines


def nested_repos(root):
    found = []
    for dirpath, dirnames, _ in os.walk(root):
        if dirpath != root and ".git" in dirnames:
            found.append(os.path.relpath(dirpath, root).replace(os.sep, "/"))
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
    return found


def tree(root, depth):
    lines = []

    def rec(path, prefix, level):
        if level > depth:
            return
        try:
            entries = sorted(os.listdir(path))
        except OSError:
            return
        entries = [e for e in entries if e not in SKIP_DIRS and not e.startswith(".")]
        dirs = [e for e in entries if os.path.isdir(os.path.join(path, e))]
        files = [e for e in entries if not os.path.isdir(os.path.join(path, e))]
        shown_files = files[:15]
        for d in dirs:
            lines.append(f"{prefix}{d}/")
            rec(os.path.join(path, d), prefix + "  ", level + 1)
        for f in shown_files:
            lines.append(f"{prefix}{f}")
        if len(files) > len(shown_files):
            lines.append(f"{prefix}... (+{len(files) - len(shown_files)} files)")

    rec(root, "", 1)
    return lines


def git_authors(root):
    if not os.path.isdir(os.path.join(root, ".git")):
        return None
    try:
        out = subprocess.run(
            ["git", "-C", root, "shortlog", "-sne", "--all"],
            capture_output=True, text=True, timeout=20,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return out.stdout.strip() or None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder")
    parser.add_argument("--depth", type=int, default=3)
    args = parser.parse_args()
    root = os.path.abspath(args.folder)
    if not os.path.isdir(root):
        sys.exit(f"Not a folder: {root}")

    lang_lines = Counter()
    lang_files = Counter()
    source_sizes = []
    key_found, docs, tests = [], [], []
    markers = []
    notebooks = []
    by_dir = defaultdict(int)

    for path in walk(root):
        rel = os.path.relpath(path, root).replace(os.sep, "/")
        name = os.path.basename(path).lower()
        ext = os.path.splitext(name)[1]
        if name in KEY_FILES:
            key_found.append(rel)
        if ext in DOC_EXTS and name not in KEY_FILES:
            docs.append(rel)
        if TEST_NAME.search(name) or TEST_DIR.search(rel):
            tests.append(rel)
        if ext == ".ipynb":
            info = notebook_info(path)
            if info:
                notebooks.append((rel, info[:3]))
                lang_lines["Jupyter Notebook"] += info[3]
                by_dir[rel.split("/")[0] if "/" in rel else "."] += info[3]
            lang_files["Jupyter Notebook"] += 1
            continue
        lang = LANG_BY_EXT.get(ext)
        if lang:
            n, m = count_lines(path)
            lang_lines[lang] += n
            lang_files[lang] += 1
            source_sizes.append((n, rel))
            by_dir[rel.split("/")[0] if "/" in rel else "."] += n
            if m:
                markers.append((m, rel))

    print(f"# Project map: {os.path.basename(root)}\n")
    nested = nested_repos(root)
    if nested:
        print("> **Warning:** nested git repositories found (possibly a duplicate clone). "
              "Check which copy is the real project before citing files:")
        for n in nested:
            print(f"> - {n}")
        print()
    print("## Languages (files, lines)")
    for lang, n in lang_lines.most_common():
        print(f"- {lang}: {lang_files[lang]} files, {n} lines")
    if notebooks:
        print("\n## Jupyter notebooks (cells, code cells, code cells with saved output)")
        for rel, (cells, code, out) in notebooks:
            note = "" if out else "  <- no saved outputs: results in the report cannot be checked here"
            print(f"- {rel}: {cells} cells, {code} code, {out} with output{note}")
    print("\n## Lines by top-level folder")
    for d, n in sorted(by_dir.items(), key=lambda x: -x[1])[:10]:
        print(f"- {d}: {n}")
    print("\n## Key config files")
    for f in key_found or ["(none found)"]:
        print(f"- {f}")
    print("\n## Documents (report, slides, notes)")
    for f in docs[:30] or ["(none found)"]:
        print(f"- {f}")
    print(f"\n## Test files ({len(tests)})")
    for f in tests[:30] or ["(none found: ask how the student verified correctness)"]:
        print(f"- {f}")
    print("\n## Largest source files (likely core logic)")
    for n, f in sorted(source_sizes, reverse=True)[:12]:
        print(f"- {f} ({n} lines)")
    print("\n## TODO/FIXME/HACK markers")
    for m, f in sorted(markers, reverse=True)[:15] or [(0, "(none)")]:
        print(f"- {f}: {m}" if m else f"- {f}")
    authors = git_authors(root)
    print("\n## Git commits per author")
    print(authors if authors else "(no git history found)")
    print(f"\n## Folder tree (depth {args.depth})\n```")
    print("\n".join(tree(root, args.depth)))
    print("```")


if __name__ == "__main__":
    main()
