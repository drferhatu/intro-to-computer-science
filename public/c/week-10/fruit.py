# Learning a label: is it an apple or an orange?
# Nearest neighbor: find the most similar example we already know, and copy its label.

# examples: (weight in grams, bumpiness from 1 = smooth to 10 = very bumpy, label)
fruits = [
    (150, 2, "apple"), (170, 1, "apple"), (140, 3, "apple"), (160, 2, "apple"),
    (130, 8, "orange"), (180, 9, "orange"), (160, 7, "orange"), (190, 8, "orange"),
]


def distance(weight1, bumps1, weight2, bumps2):
    # how different are two fruits? (10 grams count as much as 1 step of bumpiness)
    return abs(weight1 - weight2) / 10 + abs(bumps1 - bumps2)


def classify(weight, bumps):
    best_label = None
    best_distance = None
    for w, b, label in fruits:
        d = distance(weight, bumps, w, b)
        if best_distance is None or d < best_distance:
            best_distance = d
            best_label = label
    return best_label


print(classify(155, 2))    # smooth, 155 g
print(classify(165, 8))    # bumpy, 165 g
print(classify(160, 5))    # in between: the nearest example decides
