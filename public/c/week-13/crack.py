# A dictionary attack: nobody "decrypts" a hash. The attacker hashes guesses and compares.

import hashlib


def sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()


# what was stolen from a careless website: user names and the hashes of their passwords
leaked = {
    "ada":   "8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92",
    "bora":  "65e84be33532fb784c48129675f9eff3a682b27168c0ea744b2cf58ee02337c5",
    "cem":   "5e884898da28047151d0e56f8dc6292773603d0d6aabbdd62a11ef721d1542d8",
    "deniz": "422daae348b367ffa17d37e6dd32d2ccf97e8cc2b6ee519737750e0ce4b81d79",
}

# the most common passwords in the world (a real attacker uses a list of millions)
guesses = ["123456", "password", "qwerty", "111111", "iloveyou", "galatasaray"]

for user, stolen_hash in leaked.items():
    found = "?"
    for guess in guesses:
        if sha256(guess) == stolen_hash:
            found = guess
            break
    print(f"{user:6} {found}")
