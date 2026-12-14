# Hashing: a one-way fingerprint of a text. Same input, same hash. Tiny change, completely different hash.

import hashlib


def sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()


for password in ["123456", "123457", "Firat2026!", "Firat2026?"]:
    print(f"{password:12} → {sha256(password)}")

print(len(sha256("a")), len(sha256("a" * 1000)))     # always 64 characters, whatever the length of the input
