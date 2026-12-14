# Salt: a random text added to each password before hashing.
# Two users with the same password now have different hashes, and a ready-made list of hashes is useless.

import hashlib
import secrets


def hash_password(password, salt):
    return hashlib.sha256((salt + password).encode()).hexdigest()


for user in ["ada", "bora"]:
    salt = secrets.token_hex(8)                 # 16 random characters, different for every user
    stored = hash_password("123456", salt)      # both users chose the same weak password
    print(f"{user:5} salt {salt}  hash {stored[:32]}...")

# The website stores the salt next to the hash. To check a login it does the same computation again:
salt = "a1b2c3d4e5f60718"
stored = hash_password("Firat2026!", salt)
print(hash_password("Firat2026!", salt) == stored)   # right password → True
print(hash_password("firat2026!", salt) == stored)   # wrong password → False
