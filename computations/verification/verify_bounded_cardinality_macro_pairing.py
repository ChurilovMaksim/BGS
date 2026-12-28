"""Finite discrete Fourier difference support and high-escape checks."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product
from math import isqrt


def field(n):
    p=4*n+1
    while any(p%d==0 for d in range(2,isqrt(p)+1)):p+=4*n
    r=next(g for g in range(2,p) if pow(g,n,p)==1 and
           all(pow(g,d,p)!=1 for d in range(1,n) if n%d==0))
    return p,r


def support_test(n):
    p,g=field(n)
    e=lambda x:pow(g,x%n,p)
    A=[(0,0),(1,0),(n//2,2),(n//2+2,3),(n-2,n-1)]
    # Arbitrary matrix elements of the test; positivity is not needed for this
    # finite Fourier support calculation.
    weights={(i,j):(7*i+11*j+13*i*j+1)%p for i,j in product(range(len(A)),repeat=2)}
    values={(x,y):sum(weights[i,j]*e((A[i][0]-A[j][0])*x+(A[i][1]-A[j][1])*y)
                      for i,j in weights)%p for x,y in product(range(n),repeat=2)}
    diffs={((a[0]-b[0])%n,(a[1]-b[1])%n) for a,b in product(A,repeat=2)}
    assert len(diffs)<=len(A)**2
    for l in product(range(n),repeat=2):
        got=sum(v*e(-l[0]*t[0]-l[1]*t[1]) for t,v in values.items())*pow(n*n,-1,p)%p
        expected=sum(weights[i,j] for i,j in weights if
                     ((A[i][0]-A[j][0])%n,(A[i][1]-A[j][1])%n)==l)%p
        assert got==expected
        if got:assert l in diffs
    return diffs


def main():
    stable=[support_test(n) for n in (11,21,31,41)]
    low=lambda k,n:tuple((v+n//2)%n-n//2 for v in k)
    # The frequencies joining remote clusters escape, while fixed within-cluster
    # differences persist. Difference sparsity, not absolute diameter, matters.
    assert (1,0) in {low(k,41) for k in stable[-1]}
    assert any(abs(low(k,41)[0])>=15 for k in stable[-1])
    print("PASS 3,204 exact two-dimensional coefficient checks of coherent arbitrary-diameter finite label unions.")
    print("Scope: finite Fourier support only; analytic support saturation is proved separately.")


if __name__=="__main__":
    main()
