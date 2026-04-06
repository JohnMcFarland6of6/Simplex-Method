import scipy.optimize
import numpy as np
from scipy.optimize import linprog

x = np.array([2,3,0,6,0,6])




def getNullset(x):
    nullset = []
    i = 0
    for val in x:
        if (val == 0):
            nullset.append(i)
        i += 1
    return nullset

def getA_b(A, nullset):
    Ab = np.empty((np.size(A, axis=0), 0))
    for i in range(0, x.size):
        if i not in nullset:
            Ab = np.c_[Ab, A[:, i]]
    return Ab

def getA_n(A, nullset):
    An = A[:, nullset]
    return An

def getC_b(c, nullset):
    Cb = np.empty(0)
    for i in range(0, c.size):
        if i not in nullset:
            Cb = np.append(Cb, c[i])
    return Cb

def getC_n(c, nullset):
    Cn = c[nullset]
    return Cn

def getAbAn(A_b, A_n):
    return np.linalg.solve(A_b, A_n)

def getr(AbAn, C_b, C_n):
    r = C_n - np.dot(C_b, AbAn)
    return r

def updateX(A, c, x):
    #r = getr()
    return 0

def get1DTranspose(arr):
    return arr.reshape((arr.size,1))


def simplex(A,c,x):

    nullset = getNullset(x)
    A_b = getA_b(A, nullset)
    A_n = getA_n(A, nullset)
    C_b = getC_b(c, nullset)
    C_n = getC_n(c, nullset)

    AbAn = getAbAn(A_b, A_n)
    r = getr(AbAn, C_b, C_n)

    min = r[0]
    minIndex = 0
    for i in range(1, r.size):
        if r[i] < min:
            min = r[i]
            minIndex = i

    enteringVar = nullset[i]


    print(r)
    pass

def main():
    A = np.array([[1,0,-1,0,0,0],
                  [1,-3,0,1,0,0],
                  [-1,1,0,0,1,0],
                  [1,1,0,0,0,1]])

    b = np.array([18,7,19])
    c = np.array([-2,1,0,0,0,0])

    simplex(A,c,x)



main()
