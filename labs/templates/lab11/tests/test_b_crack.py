"""Part B"""
from conftest import run


def test_crack_function():
    """crack.py: crack() returns the matching guess, or None when no guess matches"""
    from crack import crack
    from hashlib import sha256
    target = sha256(b"monkey").hexdigest()
    assert crack(target, ["dragon", "monkey", "admin"]) == "monkey", "crack() should return the guess whose hash matches"
    assert crack(target, ["dragon", "admin"]) is None, "crack() should return None when nothing matches"


def test_crack_weak_passwords():
    """crack.py finds the five weak passwords: ada, cem, deniz, firat, gul"""
    lines = run("crack.py").splitlines()
    for expected in ["ada: 123456", "cem: galatasaray", "deniz: hello123", "firat: elazig", "gul: qwerty123"]:
        assert expected in lines, f"expected the line {expected!r}; got {lines}"


def test_crack_strong_passwords_and_order():
    """crack.py prints 'user: ?' for the strong passwords, keeps the order of the file, and ends with 'Cracked 5 of 8'"""
    lines = [l for l in run("crack.py").splitlines() if l.strip()]
    assert "bora: ?" in lines and "elif: ?" in lines and "hakan: ?" in lines, f"bora, elif and hakan are not in the word list; got {lines}"
    assert [l.split(":")[0] for l in lines[:8]] == ["ada", "bora", "cem", "deniz", "elif", "firat", "gul", "hakan"], f"keep the order of leaked.txt; got {lines}"
    assert lines[-1] == "Cracked 5 of 8", f"the last line should be 'Cracked 5 of 8'; got {lines[-1]!r}"
