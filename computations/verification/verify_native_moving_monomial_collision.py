#!/usr/bin/env python3
"""Finite exact kernel for common tracial monomial bases and column collision tensors."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb,factorial


def symmetric(n,k):
    basis=list(product(range(n),repeat=k)); orbit={x:tuple(sorted(x)) for x in basis}
    sizes=Counter(orbit.values()); d=comb(n+k-1,k)
    assert len(sizes)==d
    def p(i,j): return F(1,sizes[orbit[i]]) if orbit[i]==orbit[j] else F(0)
    def r(i,j): return int(i==j and len(set(i))==1)
    alpha=F(n,d)
    assert sum(p(x,x) for x in basis)==d
    assert sum(p(x,y)**2 for x in basis for y in basis)==d
    assert sum(r(x,y)*p(x,y) for x in basis for y in basis)==n
    xnorm=sum((r(x,y)-alpha*p(x,y))**2 for x in basis for y in basis)
    assert xnorm==n-n*n*F(1,d)
    for pi in permutations(range(k)):
        # Orthogonality to every true Haar permutation tensor.
        assert sum(r(t,tuple(t[i] for i in pi))-alpha*p(t,tuple(t[i] for i in pi)) for t in basis)==0
    return d

def rotation(n,i,j,c=F(3,5),s=F(4,5)):
    u=[[F(int(a==b)) for b in range(n)] for a in range(n)]
    u[i][i]=u[j][j]=c; u[i][j]=-s; u[j][i]=s
    return u

def towers(cols,h,k,weights):
    n=cols*h; ss=sum(x*x for x in weights)*h
    assert ss>0 and len(weights)==cols
    step=lambda i: (i//h)*h+(i%h+1)%h
    a=[F(w) for w in weights for _ in range(h)]
    assert sum(t*t for j,t in enumerate(a) if j%h==h-1)==F(ss,h)
    # This unitary is exactly the column shift except for two terminal
    # input vectors, where an order-one rational rotation occurs.
    g=rotation(n,h-1,2*h-1)
    u=[[g[(i//h)*h+(i%h-1)%h][j] for j in range(n)] for i in range(n)]
    assert all(sum(u[i][j]*u[i][t] for i in range(n))==int(j==t) for j,t in product(range(n),repeat=2))
    assert all(sum((u[i][j]-int(i==step(j)))**2 for i in range(n))==0 for j in range(n) if j%h!=h-1)
    # Squared Hilbert--Schmidt overlap identity for pushed rank-one
    # tensor projectors, independent from the telescope upper bound.
    shifted=sum(a[i]*a[j]*u[i][j]**(2*k) for i,j in product(range(n),repeat=2))
    residual=2-2*shifted/ss
    row_error=sum(a[j]**2*sum((u[i][j]-int(i==step(j)))**2 for i in range(n)) for j in range(n))/ss
    assert F(0)<=residual<=(2*k)**2*row_error
    assert row_error<=F(4,h)
    assert sum(a)==h*sum(weights)
    # If weights sum to zero, every permutation contraction vanishes.
    if sum(weights)==0: assert sum(a)==0
    return residual

def main():
    for n,k in [(2,2),(2,3),(2,4),(3,2),(3,3),(4,2)]:
        symmetric(n,k)
    trials=positive=0
    for h,k,w in product((2,3,5),(2,3,4),((1,1,1),(1,-1,0),(2,-3,1),(1,0,0))):
        x=towers(3,h,k,w); trials+=1; positive+=bool(x)
    assert positive
    # Small-residual singular directions do not imply an algebraic eigenvalue:
    # in a nilpotent one-sided shift, normalized constant column has energy 1/m.
    for m in (3,7,17,41):
        v=[1]*m
        shifted=[0]+v[:-1]
        assert F(sum((a-b)**2 for a,b in zip(v,shifted)),m)==F(1,m)
        for _ in range(m-1): shifted=[0]+shifted[:-1]
        assert shifted==[0]*m
    print("6 symmetric-occupation/Haar projector fixtures; all permutation trace tests PASS")
    print(f"{trials} signed column, degree and height combinations ({positive} positive residuals) PASS")
    print("Terminal mass, rational orthogonals, weighted telescope, trace zero, nilpotent boundary PASS")
    print("Finite controls only; no quantitative native diagonal-stage schedule or actual eigenvalue certified.")

if __name__=="__main__": main()
