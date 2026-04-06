import scipy.optimize
import numpy as np
from scipy.optimize import linprog


A = np.array([[6,0,6,0,1,8,6,3,5,3],
    [6,6,3,8,0,1,4,1,0,5],
    [7,4,9,2,0,3,3,0,7,9]])
b = np.array([18,7,19])

c = np.array([1,1,1,1,1,1,1,1,1,1])

bounds = [(0, None)] * 10 #makes all vars greater than zero, no upper bound
ans = linprog(c, A_eq=A, b_eq=b, bounds=bounds)

print("Solution:\n", ans.x)
print("minimum: ", ans.fun)

print("Solution * 99:\n", ans.x * 99.0)
print("Minimum * 99:\n", ans.fun * 99.0)


