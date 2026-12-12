#!/usr/bin/env python3
"""Exact finite rank-defect and minimal-flag checks for permutation cycles."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q

def components(n, edges):
    par=list(range(n))
    def root(i):
        while par[i]!=i:
            i=par[i]
        return i
    for i in range(n):
        if (edges>>i)&1:
            par[root(i)]=root((i+1)%n)
    return [root(i) for i in range(n)]

def check(n, t):
    full=(1<<n)-1
    dim=2*n
    values=[]
    comps=[components(n,s) for s in range(full+1)]
    for s in range(1<<dim):
        C,R=s&full,s>>n
        labels=comps[R]
        u=len({labels[i] for i in range(n) if (C>>i)&1})
        r=n-len(set(labels))+u
        val=r-t*C.bit_count()-(1-t)*R.bit_count()
        values.append(val)
    mval=min(values)
    minima=[i for i,v in enumerate(values) if v==mval]
    z=Q(n)*t-1
    whole=(1<<dim)-1
    edge_only=full<<n
    if z<0:
        assert minima==[edge_only]
        r=1
    elif z==0:
        assert minima==[0,edge_only,whole]
        r=3
    else:
        assert minima==[0,whole]
        r=2
    rho=n*(1-t)+min(values)
    assert rho==min(Q(n-1),n*(1-t))
    assert all(x & y==x for x,y in zip(minima,minima[1:]))
    return len(values),r-1

def main():
    total=0
    count=0
    for n in range(1,8):
        ts=[Q(1,n+1)]
        if n>1:
            ts += [Q(1,n), Q(1,n)+Q(n-1,2*n)]
        for t in ts:
            c,logs=check(n,t)
            total+=c
            count+=1
            if len(ts)>1:
                assert logs in (0,1,2)
    print(f"PASS {count} cycle/weight cases, {total} exact rank-defect subsets.")

if __name__=="__main__":
    main()
