#!/usr/bin/env python3
"""Exhaustive small full partition and randomized larger matching/exceptional arc budgets."""
from collections import Counter
import json, random
from replay_native_disjoint_renewal_bridge import parts, kind, check
def ek(i,j):return (min(i,j),max(i,j))
def pack(P,forbid):
    k=len(P)
    if k<=3:return 0,0
    left={ek(i,(i+1)%k) for i in range(k)};right={ek(P[i],P[(i+1)%k]) for i in range(k)};ex=left-right;c=set(ex)-forbid
    dep={i:{i} for i in range(k)}
    for x,y in left|right:dep[x].add(y);dep[y].add(x)
    nu=0
    while c:
        a,b=min(c);near=dep[a]|dep[b];g={edge for edge in c if edge[0] in near or edge[1] in near};check(1<=len(g)<=16,'actual deletion cost');c-=g;nu+=1
    check(len(ex)<=16*nu+len(forbid),'packing after legitimate exceptional gap exclusions')
    return len(ex),nu
def full_pi(p,m):
    E=D=B=0;pairs=[];badplus=set()
    for g in p:
        a=sum(i<m for i in g);b=len(g)-a;r=len(g);v=r-(2 if a and b else 1);E+=v
        if v:
            D+=r;B+=1;badplus.update(i for i in g if i<m)
        elif a and b:pairs.append((g[0],g[1]-m))
    check(D<=3*E and 2*B<=D,'exceptional site budget')
    k=len(pairs);pairs.sort();P=sorted(range(k),key=lambda j:pairs[j][1]);fb=set()
    for j in range(k):
        a,b=pairs[j][0],pairs[(j+1)%k][0]
        if any(0<(x-a)%m<((b-a)%m or m) for x in badplus):fb.add(ek(j,(j+1)%k))
    check(len(fb)<=D,'test actual excluded positive gaps')
    d,nu=pack(P,fb);J=max(E,nu);c=kind(p,m)[0]
    check((c in ('bad','broken'))==(J>=1),'exact retained vs discarded classification')
    check(d<=19*J and 6*E+d<=25*J,'entropy rank')
    return (E,d,nu,J)
def main():
    hr=Counter();discard=exc=both=ns=0
    for m in range(1,6):
        for p in parts(tuple(range(2*m))):
            E,d,v,J=full_pi(p,m);ns+=1;hr[J]+=1;discard+=bool(J);exc+=bool(E);both+=bool(E and v)
    rng=random.Random(301212);extra=0;high=0;maxdeletions=0
    for k in (3,4,5,8,13,16,24,46,89):
        for _ in range(120):
            P=list(range(k));rng.shuffle(P);E=rng.randrange(0,max(2,k//7))
            F=set(rng.sample([ek(i,(i+1)%k) for i in range(k)],rng.randint(0,min(3*E,k))))
            d,nu=pack(P,F);J=max(E,nu);check(d<=19*J and 6*E+d<=25*J,'growing synthetic entropy');extra+=1;high=max(high,nu)
    real=bothreal=0
    for k in (4,5,8,13,16,24):
        for j in range(130):
            cut=2+j%2;m=k+cut;lp=list(range(m));lm=list(range(m,2*m));rng.shuffle(lp);rng.shuffle(lm)
            blocks=[(min(a,b),max(a,b)) for a,b in zip(lp[cut:],lm[cut:])]
            if cut==2:blocks.extend([tuple(sorted(lp[:2])),tuple(sorted(lm[:2]))])
            else:blocks.extend([tuple(sorted(lp[:2]+lm[:1])),tuple(sorted(lp[2:3]+lm[1:3]))])
            E,d,nu,J=full_pi(tuple(sorted(blocks)),m);check(E==2,'genuine exception charge for added pure pair or mixed triples');real+=1;bothreal+=bool(nu)
    check(bothreal>400,'test joint exception/order cases not present among tiniest exhaustive clocks')
    return dict(actual_synthetic_partitions=real,joint_exception_and_packing_positive=bothreal,exhaustive_partitions=ns,non_dihedral_or_exceptional=discard,exceptional=exc,simultaneously_exceptional_and_induced=both,rank_histogram=sorted(hr.items()),larger_order_controls=extra,largest_selected_cardinality=high)
if __name__=='__main__':print(json.dumps(main(),indent=2))
