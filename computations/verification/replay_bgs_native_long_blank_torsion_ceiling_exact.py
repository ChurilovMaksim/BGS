"""Finite exact revival subgroup, blank exclusions, and extraction normalization."""
from fractions import Fraction as F
from itertools import product


def need(x):
    if not x:
        raise ArithmeticError("long blank torsion control")


L=((3,-4),(-2,3))
I=((1,0),(0,1))


def mm(a,b,d=None):
    f=(lambda x:x%d) if d else (lambda x:x)
    return tuple(tuple(f(sum(x*y for x,y in zip(row,col))) for col in zip(*b)) for row in a)


def mpow(a,t,d):
    z=I
    while t:
        if t&1:
            z=mm(z,a,d)
        a=mm(a,a,d)
        t//=2
    return z


def mv(a,b):
    return tuple(sum(x*y for x,y in zip(row,b)) for row in a)


def centered(x,N):
    return tuple((v+(N-1)//2)%N-(N-1)//2 for v in x)


def main():
    N=41
    a,b,r=1,0,0
    while not (a>=4*N or 2*b*b>=(4*N-a)**2):
        a,b,r=3*a+4*b,2*a+3*b,r+1
    need(r>0)
    for n in range(1,19):
        q=41**n
        t=5*q//41
        for j in (11,12,13,14):
            need(mpow(L,j*t,q)==I)
            need(F(5,4)<F(j*t,q)<F(7,4))
    need(mpow(L,5,10**9)==((3363,10**9-4756),(10**9-2378,3363)))
    checks=0
    for v in product(range(N),repeat=2):
        if v==(0,0):
            continue
        x=centered(v,N)
        run=0
        for _ in range(5+2*r):
            y=mv(L,x)
            z=centered(y,N)
            run=run+1 if y==z else 0
            need(run<2*r)
            x=z
        checks+=1
    from math import gcd
    P=[I]
    for _ in range(40):
        P.append(mm(P[-1],L))
    def diff(a,b):
        return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))
    def dt(a):
        (x,y),(z,w)=a
        return x*w-y*z
    partitions=0
    for m in range(2,41):
        A=diff(P[m],I)
        for j in range(1,m):
            g=gcd(j,m)
            B=tuple(tuple(sum(P[k][x][y] for k in range(0,m,g)) for y in range(2)) for x in range(2))
            T=tuple(tuple(sum(P[k][x][y] for k in range(0,j,g)) for y in range(2)) for x in range(2))
            need(mm(B,diff(P[j],I))==mm(A,T))
            need(dt(B)*dt(diff(P[g],I))==dt(A))
            partitions+=1
    G=list(product(range(4),repeat=2))
    H=[x for x in G if not (x[0]%2 or x[1]%2)]
    f={(0,0):1,(1,0):2,(3,0):2}
    hperp=H
    c=F(sum(f.values()),len(G))
    # For characters in H-perp, values at the support are +1 or -1.
    spectrum=[F(sum(z*(-1)**((k[0]*x[0]+k[1]*x[1])//2) for x,z in f.items()),len(G))
              for k in hperp]
    need(sum(spectrum)==F(1,len(H)))
    need(c==spectrum[0] and c>F(1,len(H)))
    need(sum(max(0,-v) for v in spectrum)>=c-F(1,len(H)))
    # Across each H coset, (x0//2,x1//2) labels four orthogonal Gram vectors.
    P=[[int(tuple(k//2 for k in x)==tuple(k//2 for k in y)) for y in G] for x in G]
    need(F(sum(map(sum,P)),len(G))==F(sum(P[i][i] for i in range(len(G))),len(H)))
    print("All 72 native upper-clock lattice containments: exact integer checks")
    print(f"Nonzero centered 41-grid displacements without a long blank: {checks}")
    print(f"Exact independent-reroot image factorization: {partitions} arithmetic cases")
    print("Exact Fourier subgroup and PSD coset extraction normalizations checked")
if __name__=="__main__":
    main()
