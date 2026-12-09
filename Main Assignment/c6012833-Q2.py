#imports sympy maths library into my script
import sympy as sp

#ensures python treats x as unknown value
x = sp.Symbol("x")

#creates the function im using and stores it as f
f = sp.sin(x**2 + 3) - sp.exp(x) + 5*x**3 - 6*x**2 + 4

#creates the derivative of the function im using and stores it as dfdx
dfdx = sp.diff(f,x)

#converts f and dfdx into python functions
f = sp.lambdify(x,f)
dfdx = sp.lambdify(x,dfdx)

#starting value of x. There are 3 roots to this equation between -1.5 and 1.5 ( i subbed in values in this region and found 3 changes of sign indicating 3 roots)
#im not too sure how to add the other roots to this code at the minte however
x0 = 0.5

#the accuaracy of my solution (the smaller the value the more accurate)
tolerance = 0.0000001

#starts my loop and repeats it until the difference between x0 and x1 is less than 0.0000001
while True:

    x1 = x0 - f(x0)/dfdx(x0)

    if abs(x1 - x0) < tolerance:
        break
        
 #ensures x0 and x1 change after every run through so the same numbers arent put through each time
    x0 = x1
    
#prints out my solution
print("The solution is", x1)



