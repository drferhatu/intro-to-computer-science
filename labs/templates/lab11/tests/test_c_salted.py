"""Part C"""
from conftest import run


def test_hash_password():
    """salted.py: hash_password is the hash of salt + password; the same password with two salts gives two hashes"""
    from hashlib import sha256
    from salted import hash_password
    assert hash_password("123456", "ab12") == sha256(b"ab12123456").hexdigest(), "hash the salt followed by the password"
    assert hash_password("123456", "ab12") != hash_password("123456", "cd34"), "different salts must give different hashes"


def test_check():
    """salted.py: check() accepts the right password and rejects a wrong one or a wrong salt"""
    from salted import check, hash_password
    stored = hash_password("Firat2026!", "a1b2c3d4e5f60718")
    assert check("Firat2026!", "a1b2c3d4e5f60718", stored) is True, "the right password with the right salt must be accepted"
    assert check("firat2026!", "a1b2c3d4e5f60718", stored) is False, "a wrong password must be rejected"
    assert check("Firat2026!", "0000000000000000", stored) is False, "the right password with another salt must be rejected"


def test_salted_program():
    """salted.py prints a new salt and hash every time, and says Correct or Wrong password"""
    first = run("salted.py", "123456\n123456\n")
    second = run("salted.py", "123456\nabc\n")
    assert first.strip().endswith("Correct"), f"same password twice should end with Correct; got {first!r}"
    assert second.strip().endswith("Wrong password"), f"a different second password should end with 'Wrong password'; got {second!r}"
    salt = lambda out: out.split("salt: ")[1].split()[0]
    assert salt(first) != salt(second), "every run must use a new random salt"
