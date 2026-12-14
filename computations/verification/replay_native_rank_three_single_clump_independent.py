"""Finite integer trace checks on an orthogonal example, not a physical limit."""
from itertools import combinations as choose, product
from math import comb, prod
from collections import Counter
from functools import lru_cache

U=((1,2,-2),(-2,2,1),(2,1,2))
n=len(U)
states=range(n)
def mm(X,Y):
    return tuple(tuple(sum(X[i][k]*Y[k][j] for k in states) for j in states) for i in states)
def diag_sum(X):
    return sum(X[i][i] for i in states)
def check(test, why):
    if not test: raise ArithmeticError(why)
P=[tuple(tuple(int(i==j) for j in states) for i in states)]
for i in range(16): P.append(mm(U,P[-1]))
check(mm(U,tuple(zip(*U)))==tuple(tuple(9*int(i==j) for j in states) for i in states), "not scaled orthogonal")
# Cyclic approach: no anchored shape, count compatible set partitions from multiplicity types.
@lru_cache(None)
def colored(q):
    cnt={(4,):1,(5,):10,(3,2):1,(6,):15,(4,2):3,(2,2,2):1}
    return tuple((colors, v) for colors in product(states,repeat=q)
                 if (v:=cnt.get(tuple(sorted(Counter(colors).values(),reverse=True)),0)))
@lru_cache(None)
def trace_on_support(gaps):
    return sum(v*prod(P[g][colors[(a+1)%len(gaps)]][colors[a]] for a,g in enumerate(gaps))
               for colors,v in colored(len(gaps)))
def direct(m,r):
    total=count=0
    windows=[set((s+j)%m for j in range(r+1)) for s in range(m)]
    for q in (4,5,6):
        for support in choose(range(m),q):
            starts=[s for s,W in enumerate(windows) if set(support)<=W]
            coeff=0
            for nsel in range(1,len(starts)+1):
                for selected in choose(starts,nsel):
                    gaps=[y-x for x,y in zip(selected,selected[1:]+(selected[0]+m,))]
                    check(sum(g>r for g in gaps)==1 and m-max(gaps)+r<=2*r, "not one short clump")
                    coeff+=(-1)**(nsel+1)
            if not coeff: continue
            check(coeff==1, "wrong multiplicity")
            count+=1
            gaps=tuple(y-x for x,y in zip(support,support[1:]+(support[0]+m,)))
            total+=coeff*trace_on_support(gaps)
    return total,count

# Independent anchored approach: put two endpoints in the active set, enumerate
# partitions into blocks of size>=2 via recursive choices, summing over block colors.
def active_partitions(S,blocks):
    if not S:
        if not blocks: yield ()
        return
    if not blocks: return
    for size in range(2,len(S)-2*(blocks-1)+1):
        for rest in choose(S[1:],size-1):
            block=(S[0],)+rest
            for B in active_partitions(tuple(a for a in S if a not in block),blocks-1):
                yield (block,)+B
@lru_cache(None)
def anchored(s):
    out=[[0]*n for i in states]
    num=0
    for q in (4,5,6):
        for ins in choose(range(1,s),q-2):
            S=(0,)+ins+(s,)
            for B in active_partitions(S,q-3):
                num+=1
                for c in product(states,repeat=len(B)):
                    labels={a:h for block,h in zip(B,c) for a in block}
                    out[labels[s]][labels[0]]+=prod(P[y-x][labels[y]][labels[x]] for x,y in zip(S,S[1:]))
    return out,num
def run():
    supports=patterns=cases=0
    for m in range(7,16):
        for r in range(3,(m-1)//2+1):
            tr,count=direct(m,r)
            rec=sum(m*diag_sum(mm(anchored(s)[0],P[m-s])) for s in range(3,r+1))
            p=sum(anchored(s)[1] for s in range(3,r+1))
            check(p==comb(r,3)+10*comb(r,4)+15*comb(r,5), "shape count")
            check(tr==rec,(m,r,tr,rec))
            check(count==m*sum(comb(r,z) for z in (3,4,5)), "support count")
            cases+=1;supports+=count;patterns+=m*p
    print("PASS exact labelled cycle traces:",cases,"bands;",supports,"supports;",patterns,"rank-3 placements")
if __name__=="__main__":run()
