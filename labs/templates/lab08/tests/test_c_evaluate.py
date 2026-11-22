"""Part C"""
from conftest import run


def test_evaluate_correct_count():
    """evaluate.py prints 'Correct: 9/10' for test.csv"""
    out = run("evaluate.py")
    assert "Correct: 9/10" in out, f"got {out!r}"


def test_evaluate_accuracy_line():
    """evaluate.py prints 'Accuracy: 90%' as its second line, and nothing else"""
    lines = [l for l in run("evaluate.py").splitlines() if l.strip()]
    assert lines[1:] == ["Accuracy: 90%"] and len(lines) == 2, f"expected two lines, got {lines}"
