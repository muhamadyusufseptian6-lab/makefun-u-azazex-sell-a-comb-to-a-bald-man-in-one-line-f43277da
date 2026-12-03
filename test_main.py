"""Tests for the Sell a Comb to a Bald Man in One Line entry.

Kit requirements (competition.yaml / RULES.txt):
- /output/entry.txt is UTF-8 text, 1-199 characters, not only whitespace.
- Deterministic: two runs produce byte-identical output.
- Stdlib only: main.py imports nothing outside the standard library.
- Single line: the entry is one sales line (no newline inside the text).
"""

import ast
import subprocess
import sys
import tempfile
from pathlib import Path

ENTRY_DIR = Path(__file__).resolve().parent
MAIN_PY = ENTRY_DIR / "main.py"


def run_main(out_dir: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(MAIN_PY)],
        capture_output=True,
        text=True,
        cwd=str(ENTRY_DIR),
        env={"OUTPUT_DIR": str(out_dir)},
        timeout=30,
    )


def read_entry(out_dir: Path) -> str:
    return (out_dir / "entry.txt").read_text(encoding="utf-8")


def test_entry_is_valid_utf8_single_line_within_199_chars(tmp_path):
    result = run_main(tmp_path)
    assert result.returncode == 0, result.stderr
    text = read_entry(tmp_path)
    assert 1 <= len(text) <= 199, f"length {len(text)} out of range"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text.strip(), "entry must be a single line"


def test_deterministic_two_runs_byte_identical(tmp_path):
    out_a, out_b = tmp_path / "a", tmp_path / "b"
    out_a.mkdir()
    out_b.mkdir()
    assert run_main(out_a).returncode == 0
    assert run_main(out_b).returncode == 0
    assert (out_a / "entry.txt").read_bytes() == (out_b / "entry.txt").read_bytes()


def test_stdlib_only():
    tree = ast.parse(MAIN_PY.read_text(encoding="utf-8"))
    allowed = set(sys.stdlib_module_names)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] in allowed, alias.name
        elif isinstance(node, ast.ImportFrom):
            assert (node.module or "").split(".")[0] in allowed, node.module
