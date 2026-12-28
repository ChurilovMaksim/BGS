"""Exact or numerical finite growing-degree Haar and genus controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from functools import lru_cache
from collections import Counter
from itertools import permutations

def norm(s):
    n=len(s); seen=set();cycles=0
    for i in range(n):
        if i not in seen:
            cycles+=1;j=i
            while j not in seen:
                seen.add(j);j=s[j]
    return n-cycles

def solid(s):
    n=len(s)
    for i in range(n-1):
        yield tuple(n-1 if j==i else i if j==n-1 else j for j in s)

def dashed(s):
    return s[:-1] if s and s[-1]==len(s)-1 else None

@lru_cache(None)
def count(s,l):
    if l<0:return 0
    if not s:return int(l==0)
    if l<norm(s):return 0
    d=dashed(s)
    return (count(d,l) if d is not None else 0)+sum(count(t,l-1) for t in solid(s))

@lru_cache(None)
def first_up(s):
    if not s:return Counter()
    ans=Counter()
    d=dashed(s)
    if d is not None:ans.update(first_up(d))
    for t in solid(s):
        if norm(t)==norm(s)+1:ans[t]+=1
        else:
            assert norm(t)==norm(s)-1
            ans.update(first_up(t))
    return ans

def p(s,g):
    return count(s,norm(s)+2*g)

checks=0
for r in range(2,7):
    states=[s for n in range(r+1) for s in permutations(range(n))]
    from fractions import Fraction
    C=max(Fraction(p(s,1),p(s,0)) for s in states)
    for s in states:
        for g in range(1,8):
            assert p(s,g)==sum(k*p(t,g-1) for t,k in first_up(s).items())
            assert p(s,g)<=C*p(s,g-1)
            if len(s)>=2:assert p(s,g)>=p(s,0)>0
            checks+=1
    print("r",r,"states",len(states),"exact first-ratio maximum",C,"recurrence+adjacent inequality PASS")
print("total state-genus checks",checks)


