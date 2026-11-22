# The fruit examples as a picture: similar fruits sit close together

import matplotlib.pyplot as plt

apples = [(150, 2), (170, 1), (140, 3), (160, 2)]
oranges = [(130, 8), (180, 9), (160, 7), (190, 8)]

plt.scatter([w for w, b in apples], [b for w, b in apples], color="tab:red", s=120, label="apple")
plt.scatter([w for w, b in oranges], [b for w, b in oranges], color="tab:orange", s=120, label="orange")
plt.scatter([165], [8], color="black", marker="*", s=250, label="new fruit: which one?")
plt.xlabel("weight (g)")
plt.ylabel("bumpiness (1–10)")
plt.legend(loc="center left")
plt.show()
