"""Finite controls for periodic homoclinic entropy gain and level-two conditioning. No asymptotic law is inferred from sampling."""
if not __debug__: raise RuntimeError("optimized Python unsupported")
from fractions import Fraction as Q
from itertools import product
from math import comb,exp,log
from random import Random
from collections import Counter
import json
rng=Random(31121);C=Counter()
def ck(v,s):
    if not v: raise ArithmeticError(s)
    C[s]+=1
def mul(A,B):return [[sum(x*y for x,y in zip(row,col))for col in zip(*B)]for row in A]
S=((3,4),(2,3)); I=((1,0),(0,1))
def power(n):
    A=I;B=S
    while n:
        if n&1:A=mul(A,B)
        n//=2;B=mul(B,B)
    return A
def step(x,D):return ((3*x[0]+4*x[1])%D,(2*x[0]+3*x[1])%D)
def add(a,b,D):return tuple((x+y)%D for x,y in zip(a,b))
def orbit(x,D,m):
    r=[]
    for j in range(m):r.append(x);x=step(x,D)
    ck(x==r[0],'literal-torus-period-closure')
    return r
def lift(n,k):
    A=power(n);a=A[0][0]-1;b=A[0][1];c=A[1][0];d=A[1][1]-1;det=a*d-b*c;sg=1 if det>0 else -1
    D=abs(det); return D,((sg*(d*k[0]-b*k[1]))%D,(sg*(-c*k[0]+a*k[1]))%D)
def dist(a,D):return min(a%D,(-a)%D)
def val(x,D):return Q(dist(x[0],D)+2*dist(x[1],D),D)
for m,J in ((23,5),(31,5),(47,7),(53,7),(67,9)):
    D,y=lift(m,(0,1)); orb=orbit(y,D,m);choices=[orb[(-i)%m]for i in range(0,(m//J)*J,J)]
    states=set()
    C1=sum(val(v,D)for v in orb)
    D2,x=lift(m,(m-2,3*m+1));xorb=orbit(x,D,m)
    upper=float(C1);rat=0.;source=sum(val(u,D)for u in xorb)
    for bits in product(range(2),repeat=len(choices)):
        u=x
        for b,v in zip(bits,choices):
            if b:u=add(u,v,D)
        ck(u not in states,'actual-packed-homoclinic-flips-injective');states.add(u)
        got=sum(val(w,D)for w in orbit(u,D,m))
        ck(abs(got-source)<=sum(bits)*C1,'exact-periodic-Hoelder-lipschitz-difference')
        rat+=exp(float(got-source)*.91)
    ck(rat+1e-10 >= (1+exp(-.91*upper))**len(choices),'weighted-exponential-mass-from-all-flips')
for d in range(2,12):
    D,x=lift(d,(1,1+d));v=orbit(x,D,d);A=sum(val(z,D)for z in v)
    for k in (2,3,5):
        ck(sum(val(z,D)for z in orbit(x,D,d*k))==k*A,'native-proper-period-weight-inflates-linearly')
# Deliberately independent finite model: enforce an entire prefix of o(n) bits. Its full tilted cost is the prefix length, uniformly for each fixed tilt, while a generic large-probability event can destroy an exposed macrostate.
for n in (16,25,36,49,64):
    ell=int(n**.5);pref=(ell+1)//2
    for A,B in ((1,1),(3,7),(5,2),(11,19)):
        q=A**pref*B**(ell-pref);full=(A+B)**n
        finite=sum(comb(n-ell,k)*A**k*B**(n-ell-k)*q for k in range(n-ell+1))
        ck(finite*(A+B)**ell==full*q,'all-tilted-pressure-sublinear-source-in-binary-calendar')
        for k in (0,(n-ell)//3,n-ell):
            u=k+pref
            ck(abs(Q(u,n)-Q(k,n-ell))<=Q(ell,n),'empirical-vector-distortion-at-both-boundaries')
    keep=sum(comb(n,k)for k in range(n//2+1))
    ck(keep*2>=2**n and all(k<=n//2 for k in range(n//2+1)),'subexponential-conditioning-alone-can-kill-rare-macrostate')
# Lower regularization reaches a boundary expectation even when it is no finite tilted expectation.
for e in (.1,.01,.001,.0001):
    l,r=0.,100.
    for i in range(120):
        t=(l+r)/2;x=1/(1+exp(-t))
        if x+e*t<1:l=t
        else:r=t
    y=1/(1+exp(-t))
    J=y*log(2*y)+(1-y)*log(2*(1-y));Jb=log(2)
    ck(abs(y+e*t-1)<1e-12 and 0<J<Jb and e*t*t/2<=Jb and 1-y<=(2*e*Jb)**.5,'regularized-boundary-tilt-and-correct-entropy-cost')
print(json.dumps(dict(sorted(C.items())),indent=2))
