#!/usr/bin/env python3
"""Exact Gaussian-rational masks and p=2 data; final logarithmic displays numerical only."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from math import log
import json
import platform
import time


def need(ok,msg):
    if not ok: raise ArithmeticError(msg)


def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sq(a): return a[0]*a[0]+a[1]*a[1]
def power(x,n):
    r=(Q(1),Q(0))
    while n:
        if n&1:r=mul(r,x)
        x=mul(x,x); n//=2
    return r
def logq(x): return log(x.numerator)-log(x.denominator)
def v2int(z):
    if not z: raise ValueError("valuation at zero")
    return (abs(z)&-abs(z)).bit_length()-1
def v2q(x): return v2int(x.numerator)-v2int(x.denominator)


def main():
    start=time.monotonic(); out={}
    for n in (3,4,5):
        b=n-1; G=n*n//4; out[n]={}
        for M in (16,32,64,128):
            # For these finite inputs take explicit rational circle points;
            # density, not this fixed rational approximation to pi, proves the theorem.
            t=[Q(355*j,113*b*M) for j in range(b)]
            nodes=[((1-x*x)/(1+x*x),2*x/(1+x*x)) for x in t]
            need(len(set(nodes))==b and all(sq(x)==1 for x in nodes),"simple rational unit nodes")
            alpha=Q(1); best=1; finite=Q(0)
            for k in range(G):
                m=M+k
                powers=[power(x,m) for x in nodes]
                S=(sum(y[0] for y in powers),sum(y[1] for y in powers))
                # Distinct exact cancellation orders at start and later clocks.
                if k==0:
                    need(sq(S)<=Q(5000, M**4),"first-clock squared normalized sum")
                else:
                    need(Q(1,M*M)<=sq(S)<=Q((8*b*G)**2,M*M),
                         "later-clock squared normalized sum")
                f=mul(add((Q(2**m),Q(0)),S),add((Q(1,2**m),Q(0)),(S[0],-S[1])))
                ff=sq(f)
                if ff==0: continue
                # ff=Norm_Q(i)/Q(F); at unique v over 2, log_2 |F|_v=-v2(ff)/2.
                finite=max(finite,-Q(v2q(ff),2*m))
                if ff**best>alpha**m:alpha,best=ff,m
            # At 2, each rational unit-circle node is a unit (unique place,
            # rational norm 1); the node 2 has absolute value 1/2. At 3, when
            # bad, it is inert and D=1. All other finite places in these sizes
            # are good, so the exact theorem gives H_v=D_v there.
            need(0<=1-finite<=Q((n-1)*(G.bit_length()-1),M),"bad-place exact bound")
            da=log(2)-logq(alpha)/(2*best)
            df=float(1-finite)*log(2)
            out[n][M]={"unit_points":b,"selected_arch_exponent":best,
                       "p2_log2_loss_exact":str(1-finite),
                       "illustrative_normalized_global_loss":round((da+df)*M/log(M),8)}
    print(json.dumps({"scope":"finite controls in Q(i); not an error-limit proof or physical spectrum",
                      "rows":out,"python":platform.python_version(),"elapsed_seconds":round(time.monotonic()-start,4),
                      "self_sha256":sha256(Path(__file__).read_bytes()).hexdigest()},sort_keys=True,indent=2))


if __name__=="__main__":main()
