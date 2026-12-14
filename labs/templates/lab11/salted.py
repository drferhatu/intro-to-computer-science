# Part C · salted.py
#
# The defence: add a random salt to every password before hashing (capsule 7).
#
#   $ python salted.py
#   Password: 123456
#   salt: 3f9c2a7b1d4e8a60
#   hash: (64 characters, different every time you run it)
#   Again: 123456
#   Correct
#
# Rules:
#   - hash_password(password, salt) returns sha256 of the salt followed by the password
#   - check(password, salt, stored) returns True if the password, hashed with that salt, equals stored
#   - new_salt() returns 16 random hexadecimal characters (it is written for you)
#   - main is written for you
#
# Hint: the lecture's salt.py

import secrets

from hashes import sha256


def new_salt():
    """Return a random salt: 16 hexadecimal characters."""
    return secrets.token_hex(8)


def hash_password(password, salt):
    """Return the SHA-256 hash of salt + password."""
    # TODO
    return ""


def check(password, salt, stored):
    """Return True if password is the right one for this salt and stored hash."""
    # TODO
    return False


def main():
    password = input("Password: ")
    salt = new_salt()
    stored = hash_password(password, salt)
    print(f"salt: {salt}")
    print(f"hash: {stored}")

    again = input("Again: ")
    if check(again, salt, stored):
        print("Correct")
    else:
        print("Wrong password")


if __name__ == "__main__":
    main()
