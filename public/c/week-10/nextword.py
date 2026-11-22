# The idea behind a language model, in 20 lines: predict the next word.
# LEARNING: read a text and count which word follows which.

text = """the cat sat on the mat . the cat ate the fish . the dog sat on the sofa .
the dog ate the bone . the cat sat on the sofa ."""

words = text.split()
followers = {}
for i in range(len(words) - 1):
    word, next_word = words[i], words[i + 1]
    if word not in followers:
        followers[word] = {}
    followers[word][next_word] = followers[word].get(next_word, 0) + 1

print(followers["cat"])        # what came after "cat", and how many times
print(followers["sat"])


# PREDICTING: the most frequent follower
def predict(word):
    options = followers[word]
    return max(options, key=options.get)


word = "dog"
sentence = [word]
for i in range(4):             # write four more words, one at a time
    word = predict(word)
    sentence.append(word)
print(" ".join(sentence))
