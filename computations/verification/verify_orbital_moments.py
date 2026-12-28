#!/usr/bin/env python3
"""Independent exact conjugacy-class Weingarten moment calculations.
Only finite k arrays and r<=6; not a rate proof or native spectrum.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
from math import prod

def cycle_type(p):
    seen=set();lens=[]
    for j in range(len(p)):
        if j in seen:continue
        n=0
        while j not in seen:
            seen.add(j);n+=1;j=p[j]
        lens.append(n)
    return tuple(sorted(lens))

def inv(p):return tuple(p.index(j) for j in range(len(p)))
def compose(p,q):return tuple(p[q[j]] for j in range(len(p)))

def solve(A,b):
    A=[list(map(Q,row))+[Q(c)] for row,c in zip(A,b)]
    for i in range(len(A)):
        j=next(j for j in range(i,len(A)) if A[j][i]);A[j],A[i]=A[i],A[j]
        t=A[i][i];A[i]=[x/t for x in A[i]]
        for j in range(len(A)):
            if j!=i:
                t=A[j][i]
                A[j]=[x-t*y for x,y in zip(A[j],A[i])]
    return [row[-1] for row in A]

def classes(r):
    ps={p:cycle_type(p) for p in permutations(range(r))}
    types=sorted(set(ps.values())); reps={c:next(p for p in ps if ps[p]==c) for c in types}
    ip={p:inv(p) for p in ps}
    rows=[]
    for tau in reps.values():
        rows.append(Counter((len(ctype),ps[compose(ip[p],tau)]) for p,ctype in ps.items()))
    ds=[p for p in ps if 1 not in ps[p]]
    centered_pairs=Counter((ps[p],ps[q],ps[compose(ip[p],q)]) for p in ds for q in ds)
    return types,rows,centered_pairs

def test(r,cache,n):
    types,rows,ctr=cache
    A=[[sum(cnt*n**l for (l,d),cnt in row.items() if d==c) for c in types] for row in rows]
    Wg=dict(zip(types,solve(A,[int(c==(1,)*r) for c in types])))
    xs=[Q((i*3)%11-5,5) for i in range(n)]
    ys=[Q((i*7)%13-6,6) for i in range(n)]
    center=lambda x:[z-sum(x)/n for z in x]
    xs=center(xs);ys=center(ys)
    px={j:sum(x**j for x in xs) for j in range(1,r+1)}
    py={j:sum(y**j for y in ys) for j in range(1,r+1)}
    moment=sum(mult*prod(px[j] for j in p)*prod(py[j] for j in q)*Wg[d]
               for (p,q,d),mult in ctr.items())
    vx=px[2]/n;vy=py[2]/n
    if r==2:
        assert moment==px[2]*py[2]/(n*n-1)
    if r%2==0:
        lead=prod(range(1,r,2))*(vx*vy)**(r//2)
        return abs(moment/lead-1)
    return abs(moment)

if __name__=="__main__":
    for r in (2,3,4,5,6):
        cache=classes(r)
        vals=[test(r,cache,n) for n in (16,64,256)]
        # Mere finite probes; no claimed monotone convergence rate.
        assert vals[-1]<Q(1,1000), (r,vals)
        print(f"Centered orbital moment r={r}, exact class-inverse errors at k=16,64,256: "+", ".join(f"{float(x):.6g}" for x in vals))
