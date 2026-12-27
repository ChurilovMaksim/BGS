#!/usr/bin/env python3
"""Independent exact controls for adaptive kinetic window and adjacent genus."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import permutations
from functools import lru_cache
from fractions import Fraction
from collections import Counter
import math
P=41
def comp(a,b):return tuple(a[i]for i in b)
def tr(n,i,j):
 a=list(range(n));a[i],a[j]=a[j],a[i];return tuple(a)
@lru_cache(None)
def ln(a):
 seen=set();c=0
 for i in range(len(a)):
    if i in seen:continue
    j=i;c+=1
    while j not in seen:seen.add(j);j=a[j]
 return len(a)-c
@lru_cache(None)
def solid(a):return tuple(comp(tr(len(a),i,len(a)-1),a) for i in range(len(a)-1))
@lru_cache(None)
def cnt(a,l):
 if l<0:return 0
 if not a:return int(l==0)
 v=cnt(a[:-1],l)if a[-1]==len(a)-1 else 0
 if l:v+=sum(cnt(b,l-1)for b in solid(a))
 return v
@lru_cache(None)
def prefix(a):
 C=Counter()
 if not a:return tuple()
 if a[-1]==len(a)-1:C.update(dict(prefix(a[:-1])))
 for b in solid(a):
    if ln(b)>ln(a):C[b]+=1
    else:
        assert ln(b)==ln(a)-1
        C.update(dict(prefix(b)))
 return tuple(C.items())
checks=0
for n in range(0,7):
 S=list(permutations(range(n)))
 for a in S:
    for g in range(1,9):
        x=cnt(a,ln(a)+2*g)
        assert x==sum(c*cnt(b,ln(b)+2*(g-1))for b,c in prefix(a))
        if n>=2:assert x>=cnt(a,ln(a))>=1
        checks+=1
print('Adjacent genus: exact independent positive prefix operator,',checks,'states/depth checks at n<=6,g<=8.')
# Exact exponent algebra of variable L. In polynomial regime choose
# H~N^(1/2+4γ), U~N^(1-u-4γ), L~N^(3/4-u/2),
# independent of γ in strict power case. Log powers considered separately by little-o proof.
checks=0;families=0
for d in range(2,81):
 for i in range(1,d):
    gamma=Fraction(i,d)
    if gamma>=Fraction(1,16):continue
    for j in range(1,d):
        u=Fraction(j,d)
        if u+8*gamma>=Fraction(1,2):continue
        H=Fraction(1,2)+4*gamma;U=1-u-4*gamma;L=(H+U)/2
        assert Fraction(1,2)<H<L<U<1
        exps=[4*gamma+u-1+L, 2*gamma-L/5, 2*gamma+Fraction(1,2)-L,2*gamma+Fraction(1,4)-L/2,2*gamma-L/4,3*gamma+(u-1)/2,2*gamma-Fraction(1,6)]
        assert all(e<0 for e in exps)
        if gamma<u:
            assert gamma<Fraction(1,18)
            families+=1
        checks+=1
print('Adaptive block: exact',checks,'strict rational exponent choices, of which',families,'satisfy growing-individual-genus with G=r.')
print('PASS independent adaptive and adjacent genus controls.')

