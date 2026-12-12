#!/usr/bin/env python3
"""Finite exact guards for two-pulse histograms and adaptive query coding."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from collections import Counter
from random import Random

def hist_and_twist(rng):
    q=rng.randrange(2,31)
    n=rng.randrange(1,401)
    states=[[] for _ in range(4)]
    for _ in range(n):
        a,b=rng.randrange(q),rng.randrange(q)
        mode=rng.randrange(3)
        v=((a,a,a,a) if mode==0 else (a,b,a,b) if mode==1 else (a,a,b,b))
        for s,z in zip(states,v):
            s.append(z)
    a,b,c,d=map(Counter,states)
    assert a+d==b+c
    mod=10**9+7
    G=[rng.randrange(mod) for _ in range(q)]
    phases=[sum(G[z] for z in v)%mod for v in states]
    assert (phases[0]+phases[3]-phases[1]-phases[2])%mod==0

def exercise(rows,seed,known=None,forced=None):
    rng=Random(seed)
    n=len(rows)
    observed={}
    counts=[]
    out=[]
    prev=0
    j=0
    for _ in range(61):
        op=(rng.randrange(8)+prev)%8
        address=(rng.randrange(n)+prev)%n
        t=rng.randrange(1,1<<n)
        if op==0:
            z=sum(bool(r&t) for r in rows) if forced is None else forced[j]
            j+=1
            counts.append(z)
            out.append((op,t,z))
            prev=z
        elif op==1:
            r=rows[address] if known is None else known[address]
            observed[address]=r
            out.append((op,address,r))
            prev=r
        else:
            if known is None:
                r=rows[address]
            else:
                r=known.get(address,0)
            # Zero always means no in the recorded one-row test below.
            yes=(r&t).bit_count() >= 1+(op%3)
            if yes:
                observed[address]=r
            out.append((op,address,t,r if yes else None))
            prev=r if yes else 0
    return out,observed,counts

def main():
    rng=Random(20261212)
    total=0
    for _ in range(800):
        hist_and_twist(rng)
    for k in range(1000):
        n=rng.randrange(2,23)
        rows=[rng.randrange(1<<n) for _ in range(n)]
        oracle,B,c=exercise(rows,k)
        replay,_,_=exercise(rows,k,B,c)
        assert replay==oracle
        total+=len(oracle)
    print(f"PASS 800 two-pulse histograms and {total} adaptive queries, exact finite algebra.")

if __name__=="__main__":
    main()
