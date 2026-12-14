"""Part A"""
from conftest import run, after_prompts


def test_sha256_function():
    """hashes.py: sha256("123456") is 8d969eef…, 64 hexadecimal characters"""
    from hashes import sha256
    assert sha256("123456") == "8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92", f"got {sha256('123456')!r}"
    assert len(sha256("")) == 64 and sha256("a") != sha256("b"), "every text has its own 64-character hash"


def test_hashes_program():
    """hashes.py prompts 'Password: ' and prints the hash of what was typed"""
    out = run("hashes.py", "password\n")
    assert "Password: " in out, f"the prompt is missing: {out!r}"
    assert after_prompts(out) == "5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8", f"got {after_prompts(out)!r}"
