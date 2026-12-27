if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
import math
# matching count, independent finite exact root-class guard, signed quadratic budgets.
ncheck=0
for q in range(1,20,2):
    ct=sum(sorted((a,c))==sorted((b,d)) for a,b,c,d in product(range(q),repeat=4))
    assert ct==2*q*q-q
    ncheck+=q**4
for M in [7,49]:
    for a,b,c in product(range(M),repeat=3):
        if M==49 and (a*17+b*13+c)%19: continue
        roots=[x for x in range(M) if (a*x*x+b*x+c)%M==0]
        for x in roots:
            derivative=(2*a*x+b)%M
            g=math.gcd(derivative,M)
            assert len({y%(M//g) for y in roots})<=2
            ncheck+=1
k=F(6183,10**9)
B=[62,68,74,80,86,93]
w=[16*(1-4*abs(F(3*s,49)-F(3,2)))**2 for s in range(22,28)]
assert sum(w)==F(14496,343)
errors=[F(2,7)*(11*k+49*60*b*b*k*k)+121*k*k for b in B]
assert max(errors)<F(298,10**6)
assert sum(a*b for a,b in zip(w,errors))<F(9,1000)
assert 7**(3*56)*57 <=10**144 <7**(3*57)*58
assert 7**(3*59)*F(1,10**160)<k*k
print(ncheck,'exact matching/root-class checks; max/weighted energy error:',float(max(errors)),float(sum(a*b for a,b in zip(w,errors))))
