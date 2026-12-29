#!/usr/bin/env python3
"""Finite group/pattern/parity controls for the joint native charge theorem.
No numerical giant propagator or bound on native Heisenberg gaps is claimed.
"""
if not __debug__: raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product, combinations
from math import factorial
from collections import Counter

def main():
    def parity(p):
        return sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2

    def permute(u,p): return tuple(u[i] for i in p)
    def multinomial(u):
        r=factorial(len(u))
        for k in Counter(u).values():r//=factorial(k)
        return r

    P=tuple(permutations(range(5)))
    Q=tuple(permutations(range(6)))
    Ps=tuple(tuple(p for p in P if parity(p)==s) for s in (0,1))
    Qs=tuple(tuple(q for q in Q if parity(q)==s) for s in (0,1))
    assert tuple(map(len,Ps))==(60,60) and tuple(map(len,Qs))==(360,360)

    # Every subgroup of the two-factor sign group, including diagonally matched
    # signs. Repeated entries must erase parity entirely in that factor.
    Hs=[{(0,0)},{(0,0),(1,0)},{(0,0),(0,1)},{(0,0),(1,1)},set(product(range(2),repeat=2))]
    U=[(0,)*5,(1,0,0,0,-1),(0,0,1,1,2),tuple(range(5))]
    V=[(0,)*6,(1,-1,0,0,0,0),(1,1,1,2,2,3),tuple(range(6))]
    count=0; observed=0
    for u,v in product(U,V):
        j=tuple(i for i,x in enumerate((u,v)) if len(set(x))==len(x))
        patt=[]
        for H in Hs:
            orbit=set()
            for a,b in H:
                # Enumerating independent full image sets is equivalent to
                # enumerating each literal permutation in the chosen parity coset.
                x={permute(u,p) for p in Ps[a]};y={permute(v,q) for q in Qs[b]}
                orbit.update(product(x,y))
            projs={tuple(h[i] for i in j) for h in H}
            size=multinomial(u)*multinomial(v)
            assert len(orbit)*2**len(j)==size*len(projs)
            count+=1; observed+=len(orbit);patt.append(len(orbit))
        if not j:assert len(set(patt))==1
        if len(j)==2:assert patt[3]==patt[4]//2

    # Independent even-kernel controls for the S5 x S6 example: the commutators
    # of two transpositions are 3-cycles, and generate the alternating groups.
    def comp(a,b):return tuple(a[i] for i in b)
    def inv(a):return tuple(a.index(i) for i in range(len(a)))
    def swap(n,i,j):p=list(range(n));p[i],p[j]=p[j],p[i];return tuple(p)
    def comm(a,b):return comp(comp(a,b),comp(inv(a),inv(b)))
    def close(gens,n):
        e=tuple(range(n));s={e};front=[e]
        while front:
            h=front.pop()
            for x in gens:
                k=comp(h,x)
                if k not in s:s.add(k);front.append(k)
        return s
    for n,All in [(5,P),(6,Q)]:
        # Under every H in the test, even 3-cycles already lie in each
        # isolated coordinate. Products of such differences generate all Alt.
        gs=[]
        for i,j,k in combinations(range(n),3):
            q=comm(swap(n,i,j),swap(n,j,k));assert parity(q)==0
            assert sum(a!=b for a,b in zip(q,range(n)))==3
            gs.extend([q,inv(q)])
        assert close(gs,n)=={p for p in All if parity(p)==0}
    # A cheapest excluded case: same simple factor admits the diagonal subgroup
    # projecting onto both copies but containing no nontrivial isolated move.
    e=tuple(range(5)); diag={(p,p) for p in Ps[0]}
    assert len(diag)==60 and len({p for p,q in diag})==len({q for p,q in diag})==60
    assert [(p,q) for p,q in diag if q==e]==[(e,e)]
    # The constancy kernel is tested on all signed ternary vectors of both sizes.
    cycle_checks=0
    for n in (5,6):
        for u in product((-1,0,1),repeat=n):
            invariant=all(permute(u,comm(swap(n,i,j),swap(n,j,k)))==u for i,j,k in combinations(range(n),3))
            assert invariant==(len(set(u))==1);cycle_checks+=1
    # Exact iid uniform factorial-moment regression, before infinite N:
    # sum over all samples in the discrete two-color circle model.
    iid_checks=0
    for n in (3,4,5):
        for k in range(1,n+1):
            left=sum(factorial(sum(x==1 for x in a))//factorial(sum(x==1 for x in a)-k)
                     for a in product((0,1),repeat=n) if sum(a)>=k)
            assert left==factorial(n)//factorial(n-k)*2**(n-k);iid_checks+=1
    print(f'PASS mixed parity pattern orbit cases={count}; enumerated pattern images={observed}; ternary charge constancy={cycle_checks}; iid factorial controls={iid_checks}; repeated-degree diagonal adversary rejected.')

if __name__ == "__main__":
    main()
