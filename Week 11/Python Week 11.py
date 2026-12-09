from matplotlib import pyplot as plt
from math import e

def f(x,y):
    return 2*x**2*y

def exact(x):
    return e**((2/3)*x**3)

x = 0
y = 1

num_steps = 20
h = 1/num_steps

x_values = [x]
y_values = [y]

for i in range(num_steps):
    
    x0 = x+h
    y0 = y+h*f(x,y)

    print("x=", x0, "y=", y0)

    x = x0
    y = y0

    x_values.append(x)
    y_values.append(y)

print("Eulers method =", y)
print("Exact answer =", exact(1))

    
