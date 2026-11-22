# Part B · size.py
#
# An online shop suggests a T-shirt size from your height and weight. It has no formula:
# it looks at earlier customers and copies the size of the most similar one (nearest neighbor).
#
#   $ python size.py
#   Height (cm): 171
#   Weight (kg): 67
#   Size: M
#
# Rules:
#   - the customers are in customers.csv (height, weight, size); load() below reads them for you
#   - the distance between two people is  |height1 - height2| + |weight1 - weight2|
#   - classify returns the size of the customer with the SMALLEST distance;
#     if two customers are equally near, the one that comes first in the file wins
#   - prompts exactly "Height (cm): " and "Weight (kg): ", output exactly "Size: " + the size
#
# Hints: abs(); the lecture's fruit.py has the same loop with best_distance and best_label

import csv


def load(filename):
    """Return the rows of a CSV file as a list of (height, weight, size) tuples."""
    with open(filename) as file:
        return [(int(row["height"]), int(row["weight"]), row["size"]) for row in csv.DictReader(file)]


def distance(height1, weight1, height2, weight2):
    """How different are two people?"""
    # TODO
    return 0


def classify(height, weight, customers):
    """Return the size of the customer nearest to (height, weight)."""
    # TODO
    return "?"


def main():
    customers = load("customers.csv")
    height = int(input("Height (cm): "))
    weight = int(input("Weight (kg): "))
    print(f"Size: {classify(height, weight, customers)}")


if __name__ == "__main__":
    main()
