#!/usr/bin/env python3
"""Finite exact counting controls for fixed paired higher moment union support."""
from collections import Counter
from itertools import product
from math import factorial, prod
import json,sys
from verify_unequal_edit_entropy import require,data,edit

def count_pairs(k,m):
    C,W=data(k,m);Z=Counter()
    for a,s in W:
        for b,t in W:Z[(s|t,edit(a,b))]+=1
    return Z

def tuple_counts(k,clocks):
    P=[count_pairs(k,m) for m in clocks]; out=Counter()
    for items in product(*(list(x.items()) for x in P)):
        sets=[a[0][0] for a in items]; ds=tuple(a[0][1] for a in items); v=prod(a[1] for a in items)
        out[len(frozenset.union(*sets)),ds]+=v
    return out,P

def run():
    counts=Counter(); witness=None
    for N,clocks in [(2,(1,1)),(3,(1,1)),(2,(1,2)),(3,(1,2)),(4,(1,2)),(3,(2,2)),(3,(1,1,1)),(2,(1,2,2))]:
        physical,_=tuple_counts(N,clocks); M=sum(clocks)
        for k in range(1,min(2*M,N)+1):
            abstract,P=tuple_counts(k,clocks); edit_counts=[]
            for x in P:
                Q=Counter()
                for (s,d),v in x.items():Q[d]+=v
                edit_counts.append(Q)
            for ds in product(*(range(m+1) for m in clocks)):
                require(physical[k,ds]*factorial(k)==abstract[k,ds]*factorial(N)//factorial(N-k),'joint union k! quotient')
                require(abstract[k,ds]<=prod(Q[d] for Q,d in zip(edit_counts,ds)),'product edit counts upper with full union restricted')
                counts['joint_union_quotients']+=1;counts['pairwise_count_upper']+=1
                if k>M and abstract[k,ds]>0:witness=(N,clocks,k,ds); counts['k_gt_total_clock_union']+=1
    require(witness is not None,'nontrivial higher union k>M witness')
    for p in (1,2,3):
        for N in range(1,9):
            for clocks in product(range((N+1)//2,2*N+1),repeat=p):
                M=sum(clocks); F=prod(factorial(m) for m in clocks); require(F<=factorial(M),'multinomial')
                counts['multinomial']+=1
                for k in range(1,min(2*M,N)+1):
                    if k<=M:require(F<=6**M*factorial(k)*N**(M-k),'k<=M normalization')
                    else:require(F*N**(k-M)<=6**M*factorial(k),'k>M normalization')
                    counts['normalization']+=1
    print(json.dumps({'status':'PASS','scope':'Finite exact counting only, not phase or full moment value','counts':dict(sorted(counts.items())),'nontrivial_k_gt_M_witness':witness},sort_keys=True))
if __name__=='__main__':
    if '--bad' in sys.argv:require(False,'adverse fail-closed')
    run()
