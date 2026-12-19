"""Finite exact hard nil tensor, quota and forced rank checks."""
from itertools import product
from math import factorial
from fractions import Fraction as F

def require(v,label):
    if not v:raise RuntimeError(label)
A=((2,-1,3),(4,5,-2),(0,7,1))
B=((1,2,-4),(-3,1,2),(2,-5,3))
d=len(A)
count=0
for x,y,u,v in product(range(d),repeat=4):
    lhs=sum(A[x][z]*A[z][y]*B[x][p]*B[p][y]
            for z,p in product(range(d),repeat=2) if z!=v and p not in (z,u))
    rhs=sum(A[x][z]*A[z][y] for z in range(d) if z!=v)*sum(B[x][p]*B[p][y] for p in range(d) if p!=u)
    rhs-=sum(A[x][z]*A[z][y]*B[x][z]*B[z][y] for z in range(d) if z not in (u,v))
    require(lhs==rhs,'nil diagonal veto')
    count+=1
print(f'{count} exact nil cap values, including coincident fixed labels')
count=0
for k in range(2,15):
    for oldS,nS,nC,mS,mC in product(range(k+1),repeat=5):
        oldC=k-oldS
        if nS+mS>oldS or nC+mC>oldC:continue
        n=nS+nC;m=mS+mC
        if oldS-nS+mC < (k+1)//2 or oldC-nC+mS < (k+1)//2:continue
        require(m>=n and (not k%2 or m>=n+1),'exact half quota')
        require(m+n<=k,'nonoverlap')
        count+=1
print(f'{count} exact functional quota cases')
count=0
for q in range(4,9):
    E=[{j,(j+1)%q} for j in range(q)]
    for D in product((False,True),repeat=q):
        if any(D[j] and D[(j+1)%q] for j in range(q)):continue
        dead=set().union(*(E[j] for j in range(q) if D[j]))
        eligible=set(range(q))-dead
        left=[j for j in range(q) if not D[j]]
        for W0 in product((False,True),repeat=len(left)):
            W=[j for j,t in zip(left,W0) if t]
            def cover(V):
                return set().union(*(E[j] for j in V)) & eligible
            s=cover(W)
            if any(cover([i for i in W if i!=j])==s for j in W):continue
            R=sum(D)+len(W)
            require(R<q,'full cycle in minimal witness')
            c=F(3,19)
            lhs=0
            rest=len(left)-len(W)
            for e in product((False,True),repeat=rest):
                b=R+sum(e)
                lhs+=c**(b-int(b==q))
            rhs=c**R*((1+c)**rest+(1/c-1)*c**rest)
            require(lhs==rhs,'conditional whole-cycle rank')
            count+=1
print(f'{count} exact forced matching and minimal-witness completions')
for n in range(1,21):
    for j in range(0,21):require(factorial(n+j)>=factorial(n)*factorial(j),'Bessel quota')
print('420 exact factorial quota bounds')
