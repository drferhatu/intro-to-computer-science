# Part C · evaluate.py
#
# How good is your size suggester? Test it on ten customers it has never seen (test.csv),
# whose real sizes we know, and count how many it gets right.
#
#   $ python evaluate.py
#   Correct: ?/10
#   Accuracy: ?%
#
# Rules:
#   - the examples to learn from are customers.csv; the questions are test.csv
#   - for every row of test.csv, call classify(height, weight, customers) and compare with the real size
#   - print exactly two lines: "Correct: <right>/<total>" and "Accuracy: <whole percent>%"
#   - no input, no other output
#
# Hints: this file IMPORTS your functions from size.py (week 9: modules); the lecture's exam.py

from size import classify, load


def main():
    customers = load("customers.csv")
    test = load("test.csv")

    correct = 0
    # TODO: count the correct guesses

    # TODO: print the two lines


if __name__ == "__main__":
    main()
