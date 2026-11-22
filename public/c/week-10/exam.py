# Testing: how good is the fruit classifier on fruits it has NEVER seen?

fruits = [
    (150, 2, "apple"), (170, 1, "apple"), (140, 3, "apple"), (160, 2, "apple"),
    (130, 8, "orange"), (180, 9, "orange"), (160, 7, "orange"), (190, 8, "orange"),
]

# new fruits with the right answers: the "exam questions"
test = [(145, 2, "apple"), (175, 3, "apple"), (150, 9, "orange"), (185, 7, "orange"), (165, 5, "apple")]


def classify(weight, bumps):
    nearest = min(fruits, key=lambda f: abs(weight - f[0]) / 10 + abs(bumps - f[1]))
    return nearest[2]


correct = 0
for weight, bumps, answer in test:
    guess = classify(weight, bumps)
    mark = "✓" if guess == answer else "✗"
    print(f"{weight} g, bumpiness {bumps}: guessed {guess:6} answer {answer:6} {mark}")
    if guess == answer:
        correct += 1

print(f"Accuracy: {correct}/{len(test)} = {100 * correct // len(test)}%")
