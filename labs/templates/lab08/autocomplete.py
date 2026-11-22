# Part A · autocomplete.py
#
# Your phone's keyboard suggests the next word. This program does the same, with the idea from the
# lecture's nextword.py: read a text, count which word follows which, then keep predicting.
#
#   $ python autocomplete.py
#   Start: we
#   we talk about the lab .
#
# Rules:
#   - read texts/corpus.txt and split it into words (it is already lowercase; "." counts as a word)
#   - prompt exactly "Start: " and turn the answer into lowercase
#   - print the start word followed by 5 predicted words, separated by single spaces
#   - the prediction for a word is the word that followed it MOST OFTEN in the text;
#     if two followers are equally frequent, the one that appeared first in the text wins
#   - if a word was never followed by anything (or is not in the text), stop there
#
# Hints: the lecture's nextword.py does almost all of this. max(options, key=options.get)


def train(words):
    """Return a dict: word → dict of (next word → how many times it followed)."""
    followers = {}
    # TODO
    return followers


def predict(followers, word):
    """Return the most frequent follower of word, or None if there is none."""
    # TODO
    return None


def main():
    with open("texts/corpus.txt") as file:
        words = file.read().split()
    followers = train(words)

    start = input("Start: ").lower()
    # TODO: build the list [start, next, next, ...] with up to 5 predictions and print it
    print(start)


if __name__ == "__main__":
    main()
