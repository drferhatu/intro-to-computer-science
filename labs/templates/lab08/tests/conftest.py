"""Shared helpers: run a Python program with stdin, capture its output."""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def run(script: str, stdin: str = "", timeout: float = 30):
    path = ROOT / script
    if not path.exists():
        pytest.fail(f"{script} is missing")
    try:
        r = subprocess.run([sys.executable, str(path)], input=stdin, capture_output=True, text=True, timeout=timeout, cwd=ROOT)
    except subprocess.TimeoutExpired:
        pytest.fail(f"{script} did not finish in {timeout}s (a loop that never ends?)")
    if r.returncode != 0 and "Traceback" in r.stderr:
        pytest.fail(f"{script} crashed: {r.stderr.strip().splitlines()[-1]}")
    return r.stdout


def after_prompts(out: str) -> str:
    """What the program printed after its last prompt (prompts end with ': ' and no newline)."""
    return out.rsplit(": ", 1)[-1].strip() if ": " in out else out.strip()
