# Part A · hashes.py
#
# A website must not store passwords. It stores their hashes (capsule 6).
#
#   $ python hashes.py
#   Password: 123456
#   8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92
#
# Rules:
#   - sha256(text) returns the SHA-256 hash of the text as 64 hexadecimal characters
#   - main prompts exactly "Password: " and prints the hash of what was typed, nothing else
#
# Hint: the lecture's digest.py.   hashlib.sha256(text.encode()).hexdigest()

import hashlib


def sha256(text):
    """Return the SHA-256 hash of text as a string of 64 hexadecimal characters."""
    # TODO
    return ""


def main():
    password = input("Password: ")
    # TODO: print the hash


if __name__ == "__main__":
    main()
