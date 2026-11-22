# Learning a number: hours of study → exam score
# The program finds the straight line that fits the examples best, then uses it to predict.

import matplotlib.pyplot as plt
import numpy as np

hours = [1, 2, 3, 4, 5, 7, 8]            # examples: what we know
score = [35, 45, 50, 62, 68, 85, 90]

slope, start = np.polyfit(hours, score, 1)        # LEARNING: the best line is  score = slope * hours + start
print(f"Each extra hour is worth about {slope:.1f} points. With 0 hours: about {start:.0f}.")

new_hours = 6
prediction = slope * new_hours + start            # PREDICTING: a student we have never seen
print(f"Prediction for {new_hours} hours: {prediction:.0f} points")

plt.scatter(hours, score, label="students we know")
plt.plot([0, 9], [start, slope * 9 + start], color="tab:orange", label="the line the program learned")
plt.scatter([new_hours], [prediction], color="tab:red", marker="*", s=200, label="prediction for 6 hours")
plt.xlabel("hours of study")
plt.ylabel("exam score")
plt.legend()
plt.show()
