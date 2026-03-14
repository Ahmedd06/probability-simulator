import matplotlib.pyplot as plt
import numpy as np


def roll_dice(n):
    dice1 = np.random.randint(1, 7, n)
    dice2 = np.random.randint(1, 7, n)
    sm = dice1 + dice2
    return sm


l = roll_dice(1000)
print(l)

plt.hist(l)
plt.savefig("graph_dice.png")
plt.show()

# if we roll 10 dices instead of 2 the distrubution will resemble more and more like a guassian graph
# it's the central limit theorem.
