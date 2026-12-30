"""Finite local-defect and complete-bin Gram controls.
Not a proof of periodic shadowing, uniform W6 amplitude/phase comparison,
or the actual protected derivative formulas.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import math
import random

def defect(l,u,v,lam):
    # A globally Lipschitz nonseparable roof on the schematic exact product
    # chart. Same contracting coordinate is shared by each paired tail.
    def f(x,y):
        return min(abs(x),abs(y))
    ul=u/lam**l
    vl=v/lam**l
    before=math.fsum(f(ul/lam**j,v*lam**j)-f(u/lam**j,v*lam**j)
                     for j in range(1,81))
    mid=math.fsum(f(u/lam**(l-j),v/lam**j) for j in range(l))
    after=math.fsum(f(u*lam**j,vl/lam**j)-f(u*lam**j,v/lam**j)
                    for j in range(81))
    return before+mid+after

def cadd(x,y):
    return x[0]+y[0],x[1]+y[1]

def cmul(x,y):
    return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]

def cs(x,c):
    return x[0]*c,x[1]*c

def norm2(x):
    return x[0]**2+x[1]**2

def run():
    rng=random.Random(20261230)
    defect_checks=gram_checks=0
    worst=0.
    for _ in range(400):
        lam=rng.uniform(5.1,5.9)
        u=rng.uniform(-.01,.01)
        v=rng.uniform(-.01,.01)
        ds=[defect(l,u,v,lam) for l in [8,16,32,64]]
        # Observe convergence for this schematic local Lipschitz example;
        # not a bound for the actual native roof.
        assert abs(ds[-1]-ds[-2])<1e-12
        worst=max(worst,abs(ds[-1]-ds[-2]))
        defect_checks+=1
    # Rational protected-scale multiplier imbalance and arbitrary grouped
    # visit counts large enough to resolve a tiny complete-bin residual.
    for power in [2,10,40,80,100]:
        delta=F(1,10**power)
        a=1-delta
        T=F(1,20)*delta
        Bs=[(F(1),F(0)),(F(4,5),F(1,5)),
            (F(3,5),F(2,5)),(F(2,3),F(-1,5))]
        for _ in range(50):
            As=[]
            for B in Bs:
                # Relative perturbation exactly bounded by δ/20.
                ex=F(rng.randrange(-10,11),15)*T
                ey=F(rng.randrange(-10,11),15)*T
                assert ex*ex+ey*ey<=T*T
                A=cmul((-a+ex,ey),B)
                As.append(A)
                Z=cadd(A,B)
                assert Z[0] > F(1,2)*delta
            counts=[rng.randrange(10**(2*power+3),10**(2*power+4))
                    for _ in Bs]
            paired=(F(0),F(0));sa=(F(0),F(0));sb=(F(0),F(0));diag=F(0)
            for n,A,B in zip(counts,As,Bs):
                sa=cadd(sa,cs(A,n));sb=cadd(sb,cs(B,n))
                paired=cadd(paired,cs(cadd(A,B),n))
                diag+=n*(norm2(A)+norm2(B))
            assert paired==cadd(sa,sb)
            M=sum(counts)
            assert norm2(paired)>delta*delta*M*M/4
            aa=norm2(sa)-sum(n*norm2(A) for n,A in zip(counts,As))
            bb=norm2(sb)-sum(n*norm2(B) for n,B in zip(counts,Bs))
            cross=2*(sa[0]*sb[0]+sa[1]*sb[1])
            assert aa>0 and bb>0 and cross<0
            assert aa+bb+cross==norm2(paired)-diag
            assert norm2(paired)-diag>delta*delta*M*M/8
            gram_checks+=1
    print(f"PASS {defect_checks} schematic isolated local-defect limits (worst final difference {worst:.3g}), {gram_checks} exact rational complete-bin Gram/phase imbalance controls down to delta=10^-100")
if __name__=="__main__":
    run()
