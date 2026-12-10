#Imports sympy and numpy maths libraries
import numpy as np
import sympy as sp

#Uploads data from the file input.csv
data = np.loadtxt("input.csv", delimiter=",")

#Gives values for a1 to a5 from the file
a1 = data[0,0]
a2 = data[1,0]
a3 = data[2,0]
a4 = data[3,0]
a5 = data[4,0]

#Sets x as an unknown value
x = sp.Symbol("x")

#Sets f as a python function
f = a1*sp.cos(a2*x + a3) + a4*sp.exp(-a5*x)

#Substitues 7 into the function whereever x appears
f7 = f.subs(x,7)
print("f(7) =", f7)

#Differentiates f twice with respect to x
fsecond = sp.diff(f,x,2)
print("The second derivative =", fsecond)

#Integrates f with respect to x between the limits given
fintegral = sp.integrate(f, (x, sp.pi, 2*sp.sqrt(10))).evalf()
print("Integral with limits 2 root 10 and pi =", fintegral)

#Creates matrix A using data from input.csv
A = data[:,1:6]

print("Matrix A:")
print(A)

#Raises A to the power of 4
A4 = np.linalg.matrix_power(A,4)

print("A to the power of 4 is:")
print(A4)

#Finds the determinant of A
detA = np.linalg.det(A)

print("Determinant of A is:")
print(detA)

#Finds the inverse of A
Ainverse = np.linalg.inv(A)

print("The inverse of A is:")
print(Ainverse)

#Finds the eigenvalues of A
eigenvalues = np.linalg.eigvals(A)

print("The eigenvalues for A are:")
print(eigenvalues)

#Finds the eigenvectors of A
eigenvectors = np.linalg.eig(A)

print("The eigenvectors for A are:")
print(eigenvectors)
