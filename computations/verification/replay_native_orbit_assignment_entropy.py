#!/usr/bin/env python3
"""Exact finite checks for the rerouting excess and its counting bounds."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import permutations
from collections import Counter
from math import comb, factorial
import json

def inverse(a):
    f=[0]*len(a)
    for i,j in enumerate(a):
        f[j]=i
    return tuple(f)

def cycles(a):
    seen=set()
    out=[]
    for i in range(len(a)):
        if i not in seen:
            row=[]
            j=i
            while j not in seen:
                row.append(j)
                seen.add(j)
                j=a[j]
            assert j==i
            out.append(row)
    return out

def main():
    reroutings=encodings=0
    tagged={}
    stir=[1]
    for n in range(1,9):
        stir=[0]+stir+[0]
        for j in range(len(stir)-1):
            stir[j]+=(n-1)*stir[j+1]
        stir.pop()
        assert sum(stir)==factorial(n)
        all_hist=Counter()
        comm=Counter()
        closed_paths=Counter()
        permitted={(i,j) for i in range(n) for j in range(n) if 0<(i-j)%n in (1,n-1,2,n-2)}
        for a in permutations(range(n)):
            ia=inverse(a)
            pi=tuple(a[(ia[(i-1)%n]+1)%n] for i in range(n))
            comm[pi]+=1
            reroutings+=1
            cc=cycles(a)
            e=n-len(cc)
            all_hist[len(cc)]+=1
            compact=tuple(sorted((i,a[i]) for row in cc for i in row[:-1]))
            assert len(compact)==e
            d=dict(compact)
            heads=sorted(set(d)-set(d.values()))
            recovered=list(range(n))
            for i,j in compact:
                recovered[i]=j
            for i in heads:
                k=i
                while k in d:
                    k=d[k]
                recovered[k]=i
            assert tuple(recovered)==a
            encodings+=1
            if all(i==j or (i,j) in permitted for i,j in enumerate(a)):
                closed_paths[e]+=1
            # Non-fixed marks are exactly forward-chronology breaks.
            assert sum(pi[i]!=i for i in range(n))==sum(a[(i+1)%n]!=(a[i]+1)%n for i in range(n))
            assert 2*sum(1 for c in cycles(pi) if len(c)>1)<=sum(pi[i]!=i for i in range(n))
        nxt=[0]*(n+2)
        for k in range(1,len(nxt)):
            nxt[k]=n*(stir[k] if k<=n else 0)+stir[k-1]
        ee=Counter()
        for a,w in comm.items():
            ee[n-len(cycles(a))]+=w
        assert all((n+1)*ee[e]==(2*nxt[n-e] if e%2==0 else 0) for e in range(n))
        assert len(comm)==factorial(n-1) and set(comm.values())=={n}
        assert comm[tuple(range(n))]==n
        assert all(all_hist[i]==stir[i] for i in range(n+1))
        assert all(v<=comb(len(permitted),e) for e,v in closed_paths.items())
        tagged[n]={"image":len(comm),"fiber_size":n,"distinct_local_encodings":sum(closed_paths.values())}
    print(json.dumps({"permutation_checks":reroutings,"deleted_edge_roundtrips":encodings,"dimensions":tagged},sort_keys=True))

if __name__=="__main__":
    main()
