import random
from matplotlib import pyplot as plt


def simulate_brithday(n):
    liste = [random.randint(1, 366) for i in range(n)]
    return len(set(liste)) < len(liste)


l = 0
for s in range(1000):
    f = simulate_brithday(23)
    if f == True:
        l += 1
print("La probabilité que deux personnes aient le même anniversaire dans un groupe de 23 personnes est de : ", l / 1000)

liste = []
for i in range(0, 80):
    l = 0
    for u in range(1000):
        f = simulate_brithday(i)
        if f == True:
            l += 1
    prob = l / 1000
    liste.append(prob)
print(liste)
colors = ["blue", "gray", "red", "orange"]

plt.axhline(y=0.5, color='red', linestyle='--')
plt.plot(liste, color=random.choice(colors))
plt.xlabel("nb")
plt.ylabel("prob")
plt.title("birthday paradox ")
plt.savefig("graph.png")
plt.show()
# this result is against our thinking , we think that the probability is pretty low but it's clearly the opposite the more we have people in a room the more it's going
# to be very likely that 2 or more share the same birthday and this could be explained by simple math logic , so we gave 365 days in a year and for example we have 377 people
# in one room , we suppose by absurd that everyone has his own birthday and every birthday is different so we have 377 birthdays which is impossible bcz we have 365 days in a year
# so its absurd and we have at least 2 that share the same birthday and that is the case for n>365 but....
# The real surprise is that it happens at n=23, not n=183 (half of 365).
# This is because we're not comparing each person to one fixed date,
# we're comparing every person to every other person.
# With 23 people there are 23*22/2 = 253 pairs to compare.
# Each pair has a 1/365 chance of matching — 253 chances is a lot.
