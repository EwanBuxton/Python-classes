import sympy as sp

x = sp.Symbol("x")

f = sp.sin(x**2 + 3) = sp.exp(x) - 5*x**3 + 6*x**2 - 4

dfdx = sp.diff(f,x)

f = sp.lambdify(x,f)
dfdx = sp.lambdify(x,dfdx)

x0 = 0.5

tolerance = 0.0000001

while True:

    x1 = x0 - f(x0)/dfdx(x0)

    if abs(x1 - x0) < tolerance:
        break
    x0 = x1

print("The solution is", x1)



