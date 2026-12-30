#!/usr/bin/env python3
"""Finite exact controls for union-support directed edit counting; no analytic assertion."""
from collections import Counter, defaultdict
from itertools import product
from math import comb, factorial, prod
import json, sys

def require(ok, msg):
    if not ok: raise RuntimeError(msg)

def data(k,m):
    C=Counter(); W=[]
    for w in product(range(k),repeat=m):
        a=[0]*(k*k)
        for i,j in zip(w,w[1:]+w[:1]): a[i*k+j]+=1
        a=tuple(a); C[a]+=1; W.append((a,frozenset(w)))
    return C,W

def degree(a,k):return tuple(sum(a[i*k:(i+1)*k]) for i in range(k))
def edit(a,b):return sum(max(x-y,0) for x,y in zip(a,b))

def run():
    count=Counter(); witness=None
    for k in range(1,5):
        for m in range(1,6):
            C,W=data(k,m); G=defaultdict(list)
            for a,c in C.items():
                n=degree(a,k); upper=m*prod(factorial(x) for x in n)
                require(c*prod(factorial(x) for x in a)<=upper,'rooted list bound')
                G[n].append((a,c)); count['list_rows']+=1
            for n, rows in G.items():
                require(sum(c*c for _,c in rows)<=m*m*factorial(m),'fixed-degree weighted square')
                count['degree_caps']+=1
            tot=sum(c*c for c in C.values())
            require(len(G)<=comb(m+k-1,k-1),'nonnegative degree composition')
            require(tot<=comb(m+k-1,k-1)*m*m*factorial(m),'all-degree square')
            count['all_degree_caps']+=1
            S=Counter(); maxdeg=Counter()
            for a,c in C.items():
                deg=Counter()
                for b,f in C.items():
                    d=edit(a,b); require(d==edit(b,a),'symmetric edit')
                    deg[d]+=1; S[d]+=c*f
                    if degree(a,k)!=degree(b,k) and d<m: count['unequal_degree_near_pairs']+=1
                    if k>m and d<m and all(x+y>0 for x,y in zip(degree(a,k),degree(b,k))):
                        count['union_k_gt_m_near_pairs']+=1; witness=(k,m,d)
                for d,z in deg.items():
                    require(z<=comb(m,d)*comb(k*k+d-1,d),'unrestricted addition neighborhood')
                    maxdeg[d]=max(maxdeg[d],z); count['row_edit_caps']+=1
            for d,z in S.items():
                require(z<=maxdeg[d]*tot,'weighted symmetric relation')
                count['weighted_edit_caps']+=1
    require(witness is not None,'nontrivial k>m union witness')
    for N in range(1,5):
        for m in range(1,4):
            C,W=data(N,m); physical=Counter()
            for a,s in W:
                for b,t in W:physical[len(s|t),edit(a,b)]+=1
            for k in range(1,min(2*m,N)+1):
                X,Z=data(k,m); abstract=Counter()
                for a,s in Z:
                    for b,t in Z:
                        if len(s|t)==k:abstract[edit(a,b)]+=1
                for d in range(m+1):
                    require(physical[k,d]*factorial(k)==abstract[d]*factorial(N)//factorial(N-k),'union abstract labeling quotient')
                    count['union_quotient_caps']+=1
    # Crude exact exponential constants for one representative fixed band N/2 <= m <= 2N.
    for N in range(1,31):
        for m in range((N+1)//2,2*N+1):
            for d in range(m+1):
                require(comb(m,d)*comb(N*N+d-1,d)<=64**m*N**d,'linear-band entropy')
                count['linear_band_entropy_caps']+=1
            for k in range(1,min(2*m,N)+1):
                if k<=m:require(factorial(m)<=2**m*factorial(k)*N**(m-k),'k<=m normalization')
                else:require(factorial(m)*N**(k-m)<=2**m*factorial(k),'k>m normalization')
                count['normalization_caps']+=1
    print(json.dumps({'status':'PASS','scope':'Finite exact counting only; no native phase or analytic closure','counts':dict(sorted(count.items())),'union_k_gt_m_witness':witness},sort_keys=True))
if __name__=='__main__':
    if '--bad' in sys.argv:
        require(False,'adverse fail-closed')
    run()
