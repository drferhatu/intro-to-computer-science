# Part B · crack.py
#
# A careless website was broken into. leaked.txt is what the thieves took: one line per user,
#     user:hash
# The passwords were hashed with SHA-256, without salt. Find the weak ones with a dictionary attack (capsule 7).
#
#   $ python crack.py
#   ada: 123456
#   bora: ?
#   ...
#
# Rules:
#   - read the guesses from wordlist.txt (one password per line) and the users from leaked.txt
#   - for every user, in the order of the file, print "user: password" if a guess has the same hash,
#     and "user: ?" if no guess matches
#   - after the users, print one last line: "Cracked N of M"
#
# Hints: this file imports your sha256 from hashes.py. line.strip() removes the newline. "ada:8d96...".split(":")

from hashes import sha256


def load_guesses(filename):
    """Return the lines of the word list as a list of strings."""
    with open(filename) as file:
        return [line.strip() for line in file if line.strip()]


def crack(stolen_hash, guesses):
    """Return the guess whose hash equals stolen_hash, or None if there is none."""
    # TODO
    return None


def main():
    guesses = load_guesses("wordlist.txt")
    cracked = 0
    total = 0
    with open("leaked.txt") as file:
        for line in file:
            user, stolen_hash = line.strip().split(":")
            total += 1
            # TODO: call crack, print the line for this user, count the cracked ones

    # TODO: print "Cracked N of M"


if __name__ == "__main__":
    main()
