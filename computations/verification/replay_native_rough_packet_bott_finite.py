"""Exact finite negative-power cyclic check and fixed-point coefficient budget."""
from fractions import Fraction as Q
from itertools import product


def check(ok):
    if not ok:
        raise ArithmeticError("Bott finite guard")


def add(a,b):
    return (a[0]+b[0],a[1]+b[1])


def sub(a,b):
    return (a[0]-b[0],a[1]-b[1])


def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def dagger(a):
    return [[(a[j][i][0],-a[j][i][1]) for j in range(2)] for i in range(2)]


def mm(a,b):
    return [[add(mul(a[i][0],b[0][j]),mul(a[i][1],b[1][j])) for j in range(2)] for i in range(2)]


I=[[(1,0),(0,0)],[(0,0),(1,0)]]


def power(a,k):
    b=I
    if k<0:
        a=dagger(a)
    for _ in range(abs(k)):
        b=mm(b,a)
    return b


def energy(x):
    return x[0]**2+x[1]**2


def run():
    # r''(0)=392*pi^2 and r''(1/2)=8*pi^2; cos(alpha)=-3/5.
    coeff= -196+Q(392,10)-Q(3,5)*Q(8,100)
    check(coeff==Q(-156848,1000))
    check(Q(313696,1000)*3>6*100)
    A=[[(1,0),(0,0)],[(0,0),(0,1)]]
    check(mm(A,dagger(A))==I)
    count=0
    for t in (Q(1,11),Q(1,24),Q(1,99),Q(1,200)):
        p,q=(1-t*t)/(1+t*t),2*t/(1+t*t)
        B=[[(p,0),(-q,0)],[(q,0),(p,0)]]
        check(mm(B,dagger(B))==I)
        C=mm(mm(mm(A,B),dagger(A)),dagger(B))
        C=[[sub(C[i][j],I[i][j]) for j in range(2)] for i in range(2)]
        size2=sum(energy(x) for row in C for x in row)
        for k,l in product(range(-7,8),repeat=2):
            if k==0 and l==0:
                continue
            R=mm(mm(power(A,k),power(B,l)),C)
            z=add(R[0][0],R[1][1])
            check(energy(z) <= (2*(1+abs(k)+abs(l))**2*size2)**2)
            count+=1
    print(count,"exact signed-power current tests; fixed-point linear budget checked")


if __name__=="__main__":
    run()
