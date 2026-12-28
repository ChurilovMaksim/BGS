"""Finite algebra only: symplectic Fourier anchor generation, exact Weyl
shift coefficients, dyadic error budgets, and stretch-sector countermodel.
No analytic group closure or full quantum norm gap is verified by computation.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from fractions import Fraction

def omega(a,b):
    n=len(a)//2
    return sum(a[i]*b[n+i]-a[n+i]*b[i] for i in range(n))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def unit(n,i,s=1):return tuple(s if j==i else 0 for j in range(n))

def main():
    steps=0; bridge_checks=0
    for d in range(1,6):
        n=2*d
        basis=[unit(n,i) for i in range(n)];S=set(basis+ [unit(n,i,-1) for i in range(n)])
        for i in range(1,d):
            v=add(basis[0],basis[i]);S.add(v);S.add(tuple(-x for x in v))
        def bracket(a,b):
            nonlocal steps
            assert a in S and b in S and omega(a,b)!=0
            S.add(add(a,b));steps+=1
        # All each-plane vectors in [-3,3]² plus a bounded reserve auxiliary basis.
        for i in range(d):
            for sx in (-1,1):
                for sy in (-1,1):
                    for m in range(3):
                        a=add(unit(n,i,m*sx),unit(n,d+i,sy));bracket(a,unit(n,i,sx))
                    for m in range(1,4):
                        for j in range(1,3):bracket(add(unit(n,i,m*sx),unit(n,d+i,j*sy)),unit(n,d+i,sy))
                        bracket(add(unit(n,i,m*sx),unit(n,d+i,sy)),unit(n,d+i,-sy))
                    for j in range(1,4):bracket(add(unit(n,i,sx),unit(n,d+i,j*sy)),unit(n,i,-sx))
        # Check integral two-hyperplane avoidance in generated subspaces, exact.
        for j in range(1,d):
            a=basis[0];b=basis[j];bridge=add(a,b);assert bridge in S
            for i in range(j):
                for v in [basis[i],basis[d+i],unit(n,i,-1),unit(n,d+i,-1)]:
                    if v==a:continue
                    if omega(a,v):assert omega(a,sub(v,a))!=0
                    else:
                        h=next(z for z in (add(basis[d],q) for q in basis[:j]+basis[d:d+j]) if omega(a,z) and omega(z,v)) if omega(a,v)==0 and v!=a and any(omega(a,z) and omega(z,v) for z in (add(basis[d],q) for q in basis[:j]+basis[d:d+j])) else None
                        if h is None:
                            candidates=[add(x,y) for x in basis[:j]+basis[d:d+j] for y in basis[:j]+basis[d:d+j]]
                            h=next(z for z in candidates if omega(a,z) and omega(z,v))
                        assert omega(a,sub(h,a)) and omega(h,sub(v,h))
                    bridge_checks+=1
        # Nonzero additive labels in disjoint planes commute; a bridge genuinely needed.
        if d>=2:
            assert all(omega(x,y)==0 for x in (basis[0],basis[d]) for y in (basis[1],basis[d+1]))
    assert bridge_checks>0
    print('PASS exact mode generation plane steps',steps,'and bridge hyperplane checks',bridge_checks,'d=1..5')
    # Exact dyadic geometric budgets independent of number of shells.
    for lo in range(3,10):
        for hi in range(lo,lo+20):
            assert sum(Fraction(1,2**j) for j in range(lo,hi+1))<Fraction(2,2**lo)
            assert sum(2**(2*j) for j in range(lo,hi+1))<2*2**(2*hi)
    # Stretch changes an open sector whose ratio initially lies in (s^-2,1).
    for s in (2,3,7):
        x,y=Fraction(1,s),Fraction(1)
        assert abs(x)<abs(y) and abs(s*x)>abs(y/s)
    print('PASS exact geometric shell budgets and reciprocal stretch sector; independent-plane commutation adverse control')
if __name__=='__main__':main()
