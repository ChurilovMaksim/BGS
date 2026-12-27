if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import itertools as it
import sympy as S
from collections import Counter
# support classification and residue pole witnesses
cases=0
for p in list(S.primerange(5,100)):
    D={(a%p,b%p) for a,b in [(1,0),(0,1),(-1,0),(0,-1),(1,-1),(-1,1)]}
    pairs=[(a,b) for a,b in it.permutations(D,2) if ((a[0]-b[0])%p,(a[1]-b[1])%p) in D]
    assert len(pairs)==12
    accepted={frozenset(((0,0),a,b)) for a,b in pairs}
    ref={(0,0),(1,0),(0,1)}
    expected=set()
    for s in (1,-1):
        for t in ref:
            expected.add(frozenset(((s*(a-t[0]))%p,(s*(b-t[1]))%p) for a,b in ref))
    assert accepted==expected
    A=(2**p+1)//3
    ell=next(iter(S.factorint(A)))
    assert ell not in (2,3)
    r=(-2)%ell
    assert pow(r,p,ell)==1 and r!=1
    for k in range(2,3*p+5):
        assert (2+pow(r,-1,ell))%ell!=0
        if k%p!=1:assert (2+pow(r,k,ell))%ell!=0
        cases+=1
print('PASS prime triangle exact support and reduction pole:',cases)
# Actual Pell matrix depth across 41-power moduli.
p=41
A=S.Matrix([[3,-4],[-2,3]])
for n in range(1,6):
    N=p**n
    for r in (1,2,4,5,10,11,5*p,5*p*p,5*p**3,5*p**4):
        def mul(B,C):return (B*C).applyfunc(lambda x:int(x)%N)
        Z=S.eye(2); B=A.copy();k=r
        while k:
            if k%2: Z=mul(Z,B)
            k//=2;B=mul(B,B)
        b=int(Z[0,1]);v=n if not b else 0
        if b:
            while b%p==0:b//=p;v+=1
        t=r;vt=0
        while t%p==0:t//=p;vt+=1
        assert v==(0 if r%5 else min(n,1+vt))
print('PASS exact Pell off-diagonal valuations, 50 runs')
# Quadratic Gauss kernel proof via cyclotomic integer sums for each small depth.
def cycloequal(C,D,p,n):
    R=p**(n-1);C=C.copy();C.subtract(D)
    return all(all(C[i+j*R]==C[i] for j in range(1,p)) for i in range(R))
cases=0
for p in (3,5):
    for n in (2,3):
        N=p**n
        for v in range(1,n):
            Q=p**(n-v)
            for u in (1,2):
                if S.gcd(u,p)!=1:continue
                rho=p**v*u; half=pow(2,-1,N)
                for diff in range(N):
                    actual=Counter((rho*half*z*z+z*diff)%N for z in range(N))
                    if diff%(p**v): expected=Counter()
                    else:
                        shift=(-(diff//p**v)**2*pow(2*u,-1,Q))%Q
                        expected=Counter((p**v*(u*pow(2,-1,Q)*z*z+shift))%N for z in range(Q))
                        expected=Counter({k:v0*p**v for k,v0 in expected.items()})
                    assert cycloequal(actual,expected,p,n),(p,n,v,u,diff)
                    cases+=1
print('PASS quotient shear exact quadratic Gauss expansion:',cases)
