# A spam filter the new way: the program learns the rules from examples

examples = [
    ("win a free prize now", "spam"),
    ("free money click here", "spam"),
    ("cheap watches click now", "spam"),
    ("are you free for lunch", "ok"),
    ("lab 8 is due on friday", "ok"),
    ("see you at the lecture", "ok"),
]

# LEARNING: count how often each word appears in spam and in ok messages
counts = {}
for text, label in examples:
    for word in text.split():
        if word not in counts:
            counts[word] = {"spam": 0, "ok": 0}
        counts[word][label] += 1


# PREDICTING: add up the evidence of every word in a new message
def is_spam(message):
    score = 0
    for word in message.lower().split():
        if word in counts:
            score += counts[word]["spam"] - counts[word]["ok"]
    return score > 0


for message in ["Win a FREE prize now", "Lab 8 is due on Friday", "Are you free for lunch?", "Cheap watches, click here"]:
    print(f"{message!r:30} → {'spam' if is_spam(message) else 'ok'}")
