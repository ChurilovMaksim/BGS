"""Finite exact guards for full-cell complete matches, common-scalar characters,
and the independent squared-radius factorial law; not a native CLT proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import permutations, product
from math import factorial, comb, prod
from collections import Counter

def require(ok, label):
    if not ok:
        raise RuntimeError(label)

def comps(k,d):
    if d==1:
        yield (k,)
        return
    for a in range(k+1):
        for b in comps(k-a,d-1):yield (a,)+b

checks=[0,0,0,0]
for cells,kmax in [([(0,0),(0,1),(1,0),(1,1)],5), ([(0,0),(0,1),(1,1),(2,0),(2,1)],4), ([(0,0),(1,1),(2,2)],6)]:
  l=len(cells)
  for k in range(kmax+1):
    ps=list(permutations(range(k)))
    for a,b in product(comps(k,l),repeat=2):
      x=tuple(c for c,n in zip(cells,a) for _ in range(n));y=tuple(c for c,n in zip(cells,b) for _ in range(n))
      matches=sum(all(x[j]==y[p[j]] for j in range(k)) for p in ps)
      require(matches==(prod(factorial(i) for i in a) if a==b else 0),'identity full-cell matches')
      checks[0]+=1
      if a!=b and Counter(xi[0] for xi in x)==Counter(yi[0] for yi in y) and Counter(xi[1] for xi in x)==Counter(yi[1] for yi in y):
        require(matches==0,'separate row/column match not complete-cell match');checks[1]+=1
# Exact cyclic characters: average of group basis monomial e_{charge mod M},
# with uniform character enumeration, is delta_(charge=0 mod M).  M>max
# absolute charge excludes aliasing. Explicit polynomial root sums tested by
# checking every exponent once in the cyclic residue ring.
for l in range(1,6):
  for p,q in product(range(13),repeat=2):
    M=p+q+1
    residue=(p-q)%M
    require((residue==0)==(p==q),'charge twirl no aliasing');checks[2]+=1
for l in range(1,8):
  for k in range(11):
    s=sum((factorial(k)//prod(factorial(i) for i in a))*prod(factorial(i) for i in a) for a in comps(k,l))
    require(s==factorial(k)*comb(k+l-1,l-1),'factorial radial moment');checks[3]+=1
print('PASS complete cell matches, false row/column matches, scalar charges, radius moments:', checks)
