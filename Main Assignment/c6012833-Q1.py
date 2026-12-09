import numpy as np
import sympy as sp

data = np.loadtxt("input.csv", delimiter=",")

a1 = data[0,0]
a2 = data[1,0]
a3 = data[2,0]
a4 = data[3,0]
a5 = data[4,0]

x = sp.Symbol("x")

f = a1*sp.cos(a2*x + a3) + a4*sp.exp(-a5*x)

f7 = f.subs(x,7)
print("f(7) =", f7)

fsecond = sp.diff(f,x,2)
print("The second derivative =", fsecond)

fintegral = sp.integrate(f, (x, sp.pi, 2*sp.sqrt(10)))
print("Integral with limits 2 root 10 and pi =", fintegral)
