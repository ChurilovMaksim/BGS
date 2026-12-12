#!/usr/bin/env python3
"""Directed rational checks of all leading run sign profiles through k=128.
The independent analytic inequalities, not this finite sweep, give
the growing-range theorem.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import comb,factorial

F={2:(Q(2121217325193251235,10**20),Q(2121217325193251236,10**20)),
   3:(-Q(7813846336531137733,10**20),-Q(7813846336531137732,10**20)),
   4:(-Q(10328,10**5),-Q(10325,10**5)),
   5:(-Q(13068,10**5),-Q(13065,10**5))}
def times(x,y):
    Z=[a*b for a in x for b in y]
    return min(Z),max(Z)

def conv(x,y):
    Z=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            Z[i+j]+=a*b
    return Z

# x=1-2t, use parity. dt is half Lebesgue on [-1,1].
POLY={2:([0,1],1),3:([1,0,3],4),4:([0,1,0,1],2),5:([1,0,10,0,5],16)}

def integral(nums):
    a=[1]
    d=1
    for z,n in zip(range(2,6),nums):
        p,q=POLY[z]
        for _ in range(n):
            a=conv(a,p)
            d*=q
    return sum(Q(w,i+1) for i,w in enumerate(a) if i%2==0)/d

def coef(k):
    h=(-k)%4
    d=(k-h)//2
    acc=(Q(0),Q(0))
    options=0
    for a in range(h+1):
        for b in range(h//2+1):
            for c in range(h//3+1):
                p=d-a-b-c
                if a+2*b+3*c!=h or p<0:
                    continue
                ns=[p,a,b,c]
                I=integral(ns)
                assert I>0
                C=(I,I)
                for z,n in zip(range(2,6),ns):
                    f=F[z]
                    C=times(C,(Q(1,factorial(n)*z**n),)*2)
                    for _ in range(n):
                        C=times(C,f)
                acc=acc[0]+C[0],acc[1]+C[1]
                options+=1
    assert options>=1
    return acc,options

def main():
    total=0
    for k in range(3,129):
        (lo,hi),opts=coef(k)
        assert lo<=hi
        if k%2==0 or k==9:
            assert lo>0
        else:
            assert hi<0
        total+=opts
        if k in (3,4,5,6,9,13):
            print(k,float(lo),float(hi))
    print(f"PASS 126 exact levels with {total} symmetry profiles, including positive odd level 9.")

if __name__=="__main__":
    main()
