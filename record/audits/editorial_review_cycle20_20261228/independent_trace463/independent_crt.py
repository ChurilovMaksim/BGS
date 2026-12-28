#!/usr/bin/env python3
"""Exact anchored distinct-label histograms via edge-subgraph inclusion-exclusion."""
from itertools import combinations,product,permutations
from collections import Counter
from math import factorial,prod,gcd,perm
import argparse,json
p=argparse.ArgumentParser()
p.add_argument('--wrong-crt-phase',action='store_true')
a=p.parse_args()
def ck(v,m):
    if not v: raise ArithmeticError(m)
def components(k,mask):
    # Direct inclusion-exclusion over unordered equal-label edges, not
    # the reduced two-group theorem or its partition Mobius formula.
    labels=list(range(k))
    for t,(i,j) in enumerate(combinations(range(k),2)):
        if mask>>t&1:
            x,y=labels[i],labels[j]
            labels=[x if z==y else z for z in labels]
    names={x:i for i,x in enumerate(dict.fromkeys(labels))}
    return tuple(names[x] for x in labels)
def action(w,x,q):
    return -pow(8,-1,q)*sum(3*x[w[j]]**2-2*x[w[j]]*x[w[(j+1)%len(w)]]+3*x[w[(j+1)%len(w)]]**2 for j in range(len(w)))%q if q>1 else 0
def phase(w,v,x,P,q):
    if q==1:return 0
    return pow(P,-1,q)*(action(w,x,q)-action(v,x,q))%q
def runs(w,B):
    return sum(w[j] in B and w[(j-1)%len(w)] not in B for j in range(len(w)))
def original_cases():
    dims=((3,3,5),(5,5,3),(3,3,7),(7,7,3),(3,9,5),(5,5,7),(7,7,5))
    words=(((0,1),(2,3)),((0,0,1),(2,2,3)),((0,0,0),(1,1,1)),((0,0,0),(1,1,2)),((0,1,1,3),(2,2,3,4)),((0,0,1,1),(0,0,1,1)),((0,0,0,0),(1,1,1,1)),((0,1,2,3),(0,1,2,4)))
    return [(*d,*w) for d,w in product(dims,words)]
rows=[];direct_count=0;graphs_count=0;dp_weight=0
for p,P,q,w,v in original_cases()+[(3,9,1,(0,1),(2,3)),(5,5,9,(0,0,0),(1,1,2)),(7,7,15,(0,0,0),(1,1,1)),(5,5,3,(0,0,0,1),(2,2,2,3)),(5,5,3,(1,0,1,1),(0,0,0,2))]:
    N=P*q;k=1+max(w+v);e=[w.count(j)-v.count(j) for j in range(k)]
    ck(sum(e)==0 and gcd(P,q)==1,'case assumptions')
    ge=Counter()
    for mask in range(1<< (k*(k-1)//2)):
        ge[components(k,mask)]+=(-1)**mask.bit_count();graphs_count+=1
    H=[0]*q
    for c,mu in ge.items():
        if mu==0:continue
        l=1+max(c);ec=[sum(e[i] for i in range(k) if c[i]==j) for j in range(l)]
        # Independently convolve all residues of P, using integer counts,
        # without the theorem's gcd formula or mod-p truncation.
        counts=[1]+[0]*(P-1)
        for E in ec[1:]:
            nxt=[0]*P
            for i,j in product(range(P),repeat=2):nxt[(i+E*j)%P]+=counts[i]
            counts=nxt;dp_weight+=P*P
        cp=counts[0];ck(sum(counts)==P**(l-1),'integer multiplicities')
        for z in product(range(q),repeat=l-1):
            y=(0,)+z
            if sum(x*t for x,t in zip(ec,y))%q:continue
            x=tuple(y[c0] for c0 in c)
            H[phase(w,v,x,P,q)]+=mu*cp
    ck(all(x>=0 for x in H),'positive exact distinct hist')
    if N<30:
        J=[0]*q
        for t in permutations(range(1,N),k-1):
            x=(0,)+t
            if sum(x0*t0 for x0,t0 in zip(x,e))%N:continue
            J[phase(w,v,x,P,q)]+=1
        ck(H==J,'independent raw distinct assignment');direct_count+=perm(N-1,k-1)
    # Independently implement source reduced run-number formula; no direct action eval.
    expected=[0]*q;expected[0]=(-1)**(k-1)*factorial(k-1)
    for n in range(1,k):
        for B in combinations(range(1,k),n):
            s=sum(e[i] for i in B)
            if s%p==0:continue
            r=runs(w,B)-runs(v,B)
            mu=(-1)**(k-2)*factorial(n-1)*factorial(k-n-1)
            for u in range(q):
                if s*u%q:continue
                idx=(-pow(4*P if not a.wrong_crt_phase else 4,-1,q)*r*u*u)%q if q>1 else 0
                expected[idx]+=mu
    ck(all((x-y)%p==0 for x,y in zip(H,expected)),f'CRT residue mismatch p={p} P={P} q={q} w={w} v={v}')
    rows.append({'p':p,'P':P,'q':q,'positive_word':w,'negative_word':v,'anchors':sum(H),'full_exact_histogram':H,'reduced':[x%p for x in H],'predicted_reduced':[x%p for x in expected],'direct_bruteforce_checked':N<30})
print(json.dumps({'fixtures':rows,'original_fixture_count':56,'extra_scope_controls':5,'subgraph_inclusion_exclusion_terms':graphs_count,'P_dynamic_count_operations':dp_weight,'raw_label_assignments_checked':direct_count,'scope':'Exact finite anchored CRT histogram and group-ring reduction modulo p. No cyclotomic nonzero inference from unevaluated polynomial, no physical magnitude/asymptotic result.'},indent=2))
