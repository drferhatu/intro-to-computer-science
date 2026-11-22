# One artificial neuron: multiply each input by a weight, add up, compare with a limit.
# The question: should I go to the picnic?

def neuron(sunny, friends_going, homework_due):
    # weights: how much each input matters (positive = for, negative = against)
    total = 3 * sunny + 2 * friends_going - 4 * homework_due
    return total >= 3          # the limit: enough reasons to go?


print(neuron(sunny=1, friends_going=1, homework_due=0))   # 3 + 2 = 5        → True
print(neuron(sunny=1, friends_going=0, homework_due=0))   # 3              → True
print(neuron(sunny=1, friends_going=1, homework_due=1))   # 3 + 2 - 4 = 1  → False
print(neuron(sunny=0, friends_going=1, homework_due=0))   # 2              → False
