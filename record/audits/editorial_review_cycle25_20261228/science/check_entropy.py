#!/usr/bin/env python3
"""Independent exact rational controls for TRACE1826 count/entropy interfaces."""
from fractions import Fraction as F
from random import Random
from math import floor
import argparse,json
def req(v,m):
    if not v:raise ArithmeticError(m)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def scale(a,c):return (a[0]*c,a[1]*c) if c>=0 else (a[1]*c,a[0]*c)
def log_unit(x):
    req(1<=x<=2,'log reduced domain')
    y=(x-1)/(x+1);n=36
    v=2*sum(y**(2*k+1)/(2*k+1) for k in range(n))
    tail=2*y**(2*n+1)/((2*n+1)*(1-y*y))
    return v,v+tail
LN2=log_unit(F(2))
def logq(x):
    req(x>0,'positive logarithm');k=0
    while x<1:x*=2;k-=1
    while x>2:x/=2;k+=1
    return add(log_unit(x),scale(LN2,F(k)))
def main():
    p=argparse.ArgumentParser();p.add_argument('--wrong-normalization',action='store_true');p.add_argument('--wrong-tail',action='store_true');a=p.parse_args()
    rng=Random(1826);cnt=0
    # Finite positive moment and count fixture with multiplicity representation.
    for N in range(7,51):
        # q approx plateau rank; R=N^3 sampling is just a fixture, not native rank.
        R=N**3;rank=2*R;rest=N**4-rank
        # A singular plateau with all retained sigma>=1-N^-2, suppressed tail.
        s=F(1)-F(1,N*N);tail=F(1,N**16)
        if a.wrong_tail:tail=F(1,2)
        for t in (F(1,N),F(1,N**2),F(1,N**6),s):
            req(rank+(rest if tail>=t else 0)==rank,'threshold count')
            cnt+=1
        for exponent in (1,2,4,6): # 2q, q=1/2,1,2,3
            total=rank*s**exponent+rest*tail**exponent
            req(total>=R and total<=3*R,'positive Schatten scale')
            cnt+=1
    # Exact rational log enclosures for entropy sandwich. Singular values are
    # rational; C-spectrum is their square. No floating point logarithms.
    entropy=0
    for _ in range(100):
        v=[F(rng.randrange(1,20),rng.randrange(20,40)) for _ in range(rng.randrange(2,9))]
        vals=[x*x for x in v];S=sum(vals);P=[x/S for x in vals]
        if a.wrong_normalization:P=[p/2 for p in P]
        req(sum(P)==1,'normalized positive trace')
        if len(set(vals))==1:continue # equality is algebraic on the uniform law
        # H2 = -log(sum p²), H1 = -Σp log p, H1/2 = 2logΣ singular - logS.
        h2=neg(logq(sum(q*q for q in P)))
        h1=(F(0),F(0))
        for q in P:h1=add(h1,scale(logq(q),-q))
        half=sub(scale(logq(sum(v)),2),logq(S))
        hinfty=neg(logq(max(P)))
        req(hinfty[1]<h2[0] and h2[1]<h1[0] and h1[1]<half[0],'strict Renyi order nonuniform fixture')
        entropy+=1
    print(json.dumps({'status':'PASS','multiplicity_count_moment_cases':cnt,'directed_rational_log_entropy_cases':entropy,'scope':'finite positive spectrum/entropy diagnostics; no native spectral or matrix proof'},sort_keys=True))
if __name__=='__main__':main()
