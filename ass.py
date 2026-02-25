import math
import random

def tanh(x):
    return math.tanh(x)

x1 = 0.05
x2 = 0.10

w1 = random.uniform(-0.5, 0.5)
w2 = random.uniform(-0.5, 0.5)
w3 = random.uniform(-0.5, 0.5)
w4 = random.uniform(-0.5, 0.5)

w5 = random.uniform(-0.5, 0.5)
w6 = random.uniform(-0.5, 0.5)
w7 = random.uniform(-0.5, 0.5)
w8 = random.uniform(-0.5, 0.5)

b1 = 0.5
b2 = 0.7

h1_input = x1*w1 + x2*w2 + b1
h2_input = x1*w3 + x2*w4 + b1

h1 = tanh(h1_input)
h2 = tanh(h2_input)

o1_input = h1*w5 + h2*w6 + b2
o2_input = h1*w7 + h2*w8 + b2

o1 = tanh(o1_input)
o2 = tanh(o2_input)

print(h1, h2)
print(o1, o2)