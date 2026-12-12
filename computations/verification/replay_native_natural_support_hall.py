#!/usr/bin/env python3
"""Exhaustive finite guard for low-degree certificates on both Hall shores."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product

def neighbors(rows,S):
    out=0
    for i,r in enumerate(rows):
        if (S>>i)&1:
            out|=r
    return out

def hall(rows,K):
    n=len(rows)
    return all(neighbors(rows,S).bit_count()>=S.bit_count()
               for S in range(1,1<<n) if S.bit_count()<=K)

def hall_large(rows,K):
    n=len(rows)
    return all(neighbors(rows,S).bit_count()>=S.bit_count()
               for S in range(1,1<<n) if S.bit_count()>=n-K+1)

def signature(rows,K):
    return tuple(r if r.bit_count()<K else -1 for r in rows)

def restricted(signature,K):
    n=len(signature)
    available=sum((1<<i) for i,r in enumerate(signature) if r>=0)
    S=available
    while S:
        if S.bit_count()<=K and neighbors(signature,S).bit_count()<S.bit_count():
            return False
        S=(S-1)&available
    return True

def main():
    matrices=guards=0
    for n in range(1,5):
        h=1<<n
        for rows in product(range(h),repeat=n):
            cols=tuple(sum(((r>>j)&1)<<i for i,r in enumerate(rows)) for j in range(n))
            matrices+=1
            for K in range(1,n+1):
                assert hall(rows,K)==restricted(signature(rows,K),K)
                assert hall(cols,K)==restricted(signature(cols,K),K)
                assert hall_large(rows,K)==hall(cols,K)
                assert hall_large(cols,K)==hall(rows,K)
                guards+=4
    print(f"PASS {matrices} labelled matrices, {guards} exact Hall certificate checks.")

if __name__=="__main__":
    main()
