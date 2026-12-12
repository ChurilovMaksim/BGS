#!/usr/bin/env python3
"""Finite additive-basis guard for the paired phase-menu construction.
It tests exact cyclic labels and the injection, not physical amplitudes.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product
from random import Random

def add(A,B,q):
    return {((a+c)%q,(b+d)%q) for a,b in A for c,d in B}

def menu(base,q):
    return {((a+i*d)%q,(a+j*d)%q)
            for d,a in enumerate(base) for i in (0,1) for j in (0,1)}

def check(base,q):
    A=menu(base,q)
    B=add(A,A,q)
    G={(i,j) for i in range(q) for j in range(q)}
    witness={}
    for b in sorted(B):
        for c in sorted(B):
            witness.setdefault(((b[0]-c[0])%q,(b[1]-c[1])%q),(b,c))
    assert set(witness)==G
    C={(0,0)}
    checks=0
    while 2*len(C)<=len(G):
        U=add(B,C,q)
        inject=set()
        for (u,v),(x,y) in witness.items():
            for a,b in C:
                key=(((x[0]+a)%q,(x[1]+b)%q),((y[0]+a)%q,(y[1]+b)%q))
                assert key[0] in U and key[1] in U
                assert ((key[0][0]-key[1][0])%q,(key[0][1]-key[1][1])%q)==(u,v)
                assert key not in inject
                inject.add(key)
        assert len(inject)==len(G)*len(C)<=len(U)**2
        C=U
        checks+=len(inject)
    assert add(C,C,q)==G
    return checks

def main():
    rng=Random(20261212)
    total=count=0
    for q in range(2,13):
        baselines=product(range(q),repeat=q) if q<=4 else (
            tuple(rng.randrange(q) for _ in range(q)) for _ in range(140))
        for a in baselines:
            total+=check(a,q)
            count+=1
    print(f"PASS {count} phase menus and {total} injective witness pairs.")

if __name__=="__main__":
    main()
