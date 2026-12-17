"""Exact chronological fourth-weight replay for principal 41-adic-shaped echoes."""
from itertools import combinations,product
from collections import defaultdict, Counter
from math import comb
def C(b,msg):
    if not b: raise ArithmeticError(msg)
def bc(n,k):return comb(n,k) if 0<=k<=n else 0
def cycword(x):
    return min(x[i:]+x[:i] for i in range(len(x)))
def cycdesc(x):
    return sum(x[i]>x[(i+1)%4] for i in range(4))
def W(q,d):
    return d*bc(q+4-d,4)+(4-d)*bc(q+3-d,4)
runs=0
for H in (5,9,13,25,41):
  for q in (1,2,3,7):
    for res in ((0,1,2,3),(0,1,H-2,H-1),(0,2,1,3)):
      for direction in (1,-1):
        order=tuple(res[::direction])
        hits=0
        for parts in product(range(q),repeat=4):
            ts=tuple(sorted((H*parts[j]+order[j],order[j]) for j in range(4)))
            r=tuple(t[1] for t in ts)
            if cycword(r)==cycword(order): hits+=1
        C(hits==W(q,cycdesc(order)),'exact cyclic chronology')
        runs+=1
    A=(0,1)
    times=tuple(q0*H+i for q0 in range(q) for i in A)
    pairable=0
    for ss in combinations(times,4):
        t=tuple(s%H for s in ss)
        if len(set(t))==2 and Counter(t[::2])==Counter(t[1::2]):pairable+=1
    pair_weight=bc(q,2)**2-bc(q+2,4)-bc(q+1,4)
    C(pairable==pair_weight==q*q*(q-1)*(q-2)//6,'exact repeated-residue chronology')
print('cyclic and repeated chronology exact guards',runs)
checked=0
for p,n in ((3,2),(5,2),(7,2),(41,1)):
    H=p**n;M=p*H;la=1+p
    x=[pow(la,j,M) for j in range(H)]
    C(len(set(x))==H,'principal unit order')
    pair=defaultdict(list)
    for i,j in combinations(range(H),2):
        pair[( (x[i]+x[j])%M,(x[i]*x[j])%M )].append((i,j))
    for group in pair.values():
        for u,v in combinations(group,2):
            C(not set(u)&set(v),'distinct closure if different pairs')
            s=sorted((r,i) for i,L in enumerate((u,v)) for r in L)
            marks=[i for r,i in s]
            C(marks not in ([0,1,0,1],[1,0,1,0]),'exact noninterleaving from clock-sum closure')
            C((sum(u)-sum(v))%H==0,'closure of bounded Weyl labels implies clock sum')
            checked+=1
print('distinct unordered closure guards',checked)
from fractions import Fraction as F
for q in range(1,100):
    total=F(q*q,8)+F(q*q*(q-1),4)+F(q*q*(q-1)*(q-2),12)-F(q*q*(q*q-1),24)
    C(total==F(q*q*(q*q+2),24),'signed total quartic leading coefficient')
print('signed leading normalization exact guards',99)
