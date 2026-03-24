# module: bulid-in & user-defined

# build in - math, random

# import random
# import random as ran

from random import choice, random

# lottery system

users = ['max', 'charles', 'lewis', 'lando', 'oscar', 'alonso']
winner = choice(users)
print(f"Congrats, {winner} you won the lottery!!")


# ludo dice

dice = int(random() * 6) + 1
print(dice)

# import math as m
from math import ceil, floor

print(ceil(17.00000001))
print(ceil(17.99999999))

print(floor(17.000001))
print(floor(17.99999999))

