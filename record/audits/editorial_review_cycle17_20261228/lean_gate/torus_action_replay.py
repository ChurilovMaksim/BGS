#!/usr/bin/env python3
"""Independent modular matrix-power, fixed-point and exact level/orbit controls."""
from collections import Counter, defaultdict
from itertools import product
P=199;K=11
A=((2,1),(1,1))
def need(ok,msg):
    if not ok:raise RuntimeError(msg)
def mul(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(r,c))%P for c in zip(*B)) for r in A)
def power(A,n):
    M=((1,0),(0,1))
    while n:
        if n&1:M=mul(M,A)
        n//=2;A=mul(A,A)
    return M
def act(M,x):
    return tuple(sum(a*b for a,b in zip(row,x))%P for row in M)
def det(M):return (M[0][0]*M[1][1]-M[0][1]*M[1][0])%P
def Q(a,b): return (a*a-a*b-b*b)%P
powers=[power(A,j) for j in range(K+1)]
need(powers[-1]==((1,0),(0,1)),'period')
for j in range(1,K):
    M=powers[j]
    B=tuple(tuple((M[r][c]-int(r==c))%P for c in range(2)) for r in range(2))
    need(det(B)!=0,'nonzero fixed-point determinant')
    need(pow(63,j,P)!=1 and pow(139,j,P)!=1,'scalar fixed-point multiplier')
for r,l in ((61,63),(137,139)):
    need(((2+r)%P,(1+r)%P)==(l,(l*r)%P),'eigenform')
need((137-61)%P!=0,'form invertibility')
c=Counter();orbits=defaultdict(set);checked=0
for x in product(range(P),repeat=2):
    if x==(0,0):continue
    q=Q(*x);c[q]+=1
    images=[act(M,x) for M in powers[:-1]]
    for j,y in enumerate(images):
        need(Q(*y)==q,'level invariance')
        if j:need(y!=x,'nonzero fixed point');checked+=1
    need(len(set(images))==K,'orbit length')
    orbits[q].add(min(images))
need(c[0]==396 and all(c[q]==198 for q in range(1,P)),'level counts')
need(len(orbits[0])==36 and all(len(orbits[q])==18 for q in range(1,P)),'orbit counts')
need(checked==(P*P-1)*(K-1),'fixed point domain')
print('PASS matrix order 11, 10 invertible fixed-point differences, two eigenforms, '+str(checked)+' nonzero-vector fixed-point exclusions, level counts 396/198, orbit counts 36/18')
