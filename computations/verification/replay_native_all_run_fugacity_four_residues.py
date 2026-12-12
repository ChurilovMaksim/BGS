#!/usr/bin/env python3
"""Exact coefficient/rank projection guard; no physical asymptotic simulation."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import comb,factorial

K=40
F={2:Q(2,101),3:-Q(5,67),4:-Q(9,88),5:-Q(12,91)}
P={2:([0,1],1),3:([1,0,3],4),4:([0,1,0,1],2),5:([1,0,10,0,5],16)}
def times(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c
def scale(a,c):
    return [x*c for x in a]
def pol(z):
    p,d=P[z]
    return scale(p,F[z]/(z*d))
def powp(a,n):
    b=[Q(1)]
    for _ in range(n):
        b=times(a,b)
    return b
def symint(a):
    return sum(x/(j+1) for j,x in enumerate(a) if j%2==0)
def bincoef(k):
    if k==0:
        return Q(1)
    if k in (1,2):
        return Q(0)
    h=(-k)%4
    d=(k-h)//2
    acc=Q(0)
    for u in range(h+1):
        for v in range(h//2+1):
            for w in range(h//3+1):
                p=d-u-v-w
                if p>=0 and u+2*v+3*w==h:
                    A=[Q(1)]
                    for z,n in zip(range(2,6),(p,u,v,w)):
                        A=times(A,scale(powp(pol(z),n),Q(1,factorial(n))))
                    acc+=symint(A)
    return acc
def grouped(r):
    h=(-r)%4
    out=[Q(0)]*(K+1)
    for u in range(h+1):
        for v in range(h//2+1):
            for w in range(h//3+1):
                if u+2*v+3*w!=h:
                    continue
                J=3*u+4*v+5*w
                A=[Q(1)]
                for z,n in zip(range(3,6),(u,v,w)):
                    A=times(A,scale(powp(pol(z),n),Q(1,factorial(n))))
                e=((r-J)//2)%2
                for p in range(e,(K-J)//2+1,2):
                    out[J+2*p]+=symint(times(A,scale(powp(pol(2),p),Q(1,factorial(p)))))
    return out
def main():
    H=[bincoef(k) for k in range(K+1)]
    for r in range(4):
        assert grouped(r)==[a if k%4==r else 0 for k,a in enumerate(H)]
    for p in range(0,K//2+1,2):
        assert H[2*p]==(F[2]/2)**p/factorial(p+1)
        if 2*p+3<=K:
            assert H[2*p+3]==(F[2]/2)**p/factorial(p)*F[3]/12*(Q(1,p+1)+Q(3,p+3))
    print("PASS 164 residue coefficient comparisons and explicit even/odd kernels.")

if __name__=="__main__":
    main()
