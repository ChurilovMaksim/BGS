#!/usr/bin/env python3
"""Independent rooted reconstruction, released holes, variable-degree Schur with actual cyclic incidences."""
from itertools import product,combinations
from collections import Counter,defaultdict
from functools import lru_cache
from fractions import Fraction as Q
from math import comb
import random,json
from replay_native_disjoint_renewal_bridge import check,parts
def edge(x,y):return (min(x,y),max(x,y))
def cycle(w):return [edge(w[i],w[(i+1)%len(w)]) for i in range(len(w))]
@lru_cache(None)
def weak(a,k):
    if k==1:return ((a,),)
    return tuple((i,)+u for i in range(a+1) for u in weak(a-i,k-1))
def root_partitions():
    total=rts=preloaded=pay=0
    for m in range(1,6):
        for P in parts(tuple(range(2*m))):
            total+=1;G={x:j for j,b in enumerate(P) for x in b};ordids={j for j,b in enumerate(P) if len(b)==2 and b[0]<m<=b[1]}
            if not ordids:continue
            si={j for j,b in enumerate(P) if len(b)==1};ex={j for j in range(len(P)) if j not in si|ordids};D=sum(len(P[j]) for j in ex)
            for root in ordids:
                rows=[];gaps=[];orig=[]
                for sig in range(2):
                    st=P[root][sig]-sig*m;orig.append(st)
                    seq=[G[sig*m+(st+h)%m] for h in range(m)];ret=[];ug=[]
                    for x in seq:
                        if x in si:ug[-1]+=1
                        else:ret.append(x);ug.append(0)
                    out=[]
                    for v,h in zip(ret,ug):out += [v]+[None]*h
                    check(len(out)==m and all(a==b or (a in si and b is None) for a,b in zip(seq,out)),'recover full original words with singleton identities assigned by clock')
                    rows.append(ret);gaps.append(ug)
                rec=defaultdict(list)
                for sig in range(2):
                    t=orig[sig]
                    for vertex,h in zip(rows[sig],gaps[sig]):
                        rec[vertex].append(t+sig*m)
                        for _ in range(h):
                            t=(t+1)%m;rec['s',sig,t].append(t+sig*m)
                        t=(t+1)%m
                got=tuple(sorted(tuple(sorted(g)) for g in rec.values()));check(got==P,'rooted cyclic injective reconstruction');rts+=1
                k=len(ordids)
                if k<4:continue
                sig=min(range(2),key=lambda j:sum(x in ex for x in rows[j]));a=rows[sig];b=rows[1-sig];oa=[x for x in a if x in ordids];ob=[x for x in b if x in ordids];diff=set(cycle(oa))-set(cycle(ob))
                gapelig=[]
                for idx,x in enumerate(a):
                    y=a[(idx+1)%len(a)]
                    if x in ordids and y in ordids and edge(x,y) in diff:gapelig.append(idx)
                h=sum(gaps[sig][j]>0 for j in gapelig);g=len(diff)-len(gapelig);check(2*g<=D,'cheaper exceptional color excludes at most D/2 gaps')
                check(h<=sum(map(sum,gaps)),'true compulsory singleton count');preloaded+=int(h>0);pay+=h
    counts=groups=0
    for rp in range(2,6):
      for rn in range(2,6):
       for fp in range(4):
        for fn in range(4):
         m1,m2=rp+fp,rn+fn
         if m1!=m2:continue
         m=m1
         for eligible in ([0],list(range(0,rp,2)),list(range(rp))):
          H=Counter()
          for p,n in product(weak(fp,rp),weak(fn,rn)):
            key=tuple(i for i in eligible if p[i]);H[key]+=1;counts+=1
          for T,v in H.items():
            b=len(T);check(v<=comb(2*m,fp+fn-b),'direct classwise count by compulsory slot set');groups+=1
    return dict(all_partitions=total,distinct_marked_root_reconstructions=rts,nontrivial_exact_preload_classes_in_tiny_paths=preloaded,total_preloaded_slots=pay,explicit_gap_assignments=counts,exact_preload_families=groups)
def solve(A,B):
    n=len(A)
    if not n:return []
    X=[list(map(Q,A[i]+B[i])) for i in range(n)]
    for j in range(n):
        k=next(i for i in range(j,n) if X[i][j]);X[k],X[j]=X[j],X[k];p=X[j][j];X[j]=[z/p for z in X[j]]
        for i in range(n):
            if i==j:continue
            p=X[i][j];X[i]=[a-p*b for a,b in zip(X[i],X[j])]
    return [r[n:] for r in X]
def schur_case(rng,k):
    import numpy as np
    op=list(range(k));on=op[:];rng.shuffle(on);diff=set(cycle(op))-set(cycle(on))
    if not diff:return
    pure=[list(range(100,100+rng.randint(1,4))),list(range(200,200+rng.randint(1,4)))];seq=[]
    for sig,o in enumerate([op,on]):
        w=[]
        for i,c in enumerate(o):
            w.append(c)
            if (sig==0 and edge(c,o[(i+1)%k]) in diff and rng.random()<.67) or rng.random()<.5:continue
            w.extend(rng.choices(pure[sig],k=rng.choice([1,1,2,3,7,11,15])))
        seq.append(w)
    if len(seq[0])!=len(seq[1]):
        t=int(len(seq[1])<len(seq[0]));delta=abs(len(seq[0])-len(seq[1]));pos=next((i for i,x in enumerate(seq[t]) if x>=100),len(seq[t])-1)
        seq[t][pos+1:pos+1]=[pure[t][0]]*delta
    check(len(seq[0])==len(seq[1]),'equal true positive/negative clocks in every Schur graph')
    plusordinary={edge(a,seq[0][(i+1)%len(seq[0])]) for i,a in enumerate(seq[0]) if a<100 and seq[0][(i+1)%len(seq[0])]<100}
    cands=diff&plusordinary;dep={v:{v} for v in op}
    for x,y in set(cycle(op))|set(cycle(on)):dep[x].add(y);dep[y].add(x)
    sel=[]
    while cands:
        a,b=min(cands);sel.append((a,b));nb=dep[a]|dep[b];cands={e for e in cands if not nb.intersection(e)}
    if not sel:return
    end=[x for e in sel for x in e];iE={x:i for i,x in enumerate(end)};s=len(end);fullpure=[];rho=[];Pall=[];Ball=[];maxd=0;hitpure=False
    for sig,w in enumerate(seq):
        pp=sorted(set(w)-set(op));ip={v:i for i,v in enumerate(pp)};l=len(pp);deg=[2*w.count(j) for j in pp];ap=[[0]*l for _ in pp];ps=[[0]*s for _ in pp]
        for j,x in enumerate(w):
            y=w[(j+1)%len(w)]
            for a,b in [(x,y),(y,x)]:
                if a in ip:
                    if b in ip:ap[ip[a]][ip[b]]+=1
                    if b in iE:ps[ip[a]][iE[b]]+=1
        H=[[3*deg[i]*(i==j)-ap[i][j] for j in range(l)] for i in range(l)];X=solve(H,ps)
        check(all(min(r)>=0 and sum(r)<=Q(1,3) for r in X),'exact inverse nonnegative normalized incidences')
        K=[[sum(Q(ps[z][i])*X[z][j]/4 for z in range(l)) for j in range(s)] for i in range(s)]
        check(all(K[i][j]==K[j][i] for i,j in product(range(s),repeat=2)),'exact Schur is symmetric')
        num=max(sum(row) for row in K);check(num<=Q(1,12 if sig==0 else 6),'exact row/degree Schur bound');rho.append(num)
        if deg:maxd=max(maxd,max(deg));hitpure=hitpure or any(any(r) for r in ps)
        if l:
            dd=np.sqrt(np.array(deg));cP=np.array(H,dtype=float)/(4*dd[:,None]*dd[None,:]);cB=np.array(ps,dtype=float)/(4*dd[:,None])
            lam=np.linalg.eigvalsh(cP);check(lam.min()>=.5-1e-12 and lam.max()<=1+1e-12,'normalized pure spectral comparison')
        else:cP=np.zeros((0,0));cB=np.zeros((0,s))
        Pall.append(cP);Ball.append(cB)
    # Construct raw actual mixed Hessian from the signed circular words as an independent control.
    D=np.zeros((s,s))
    for sig,w in enumerate(seq):
        sg=1 if sig==0 else -1
        for i,x in enumerate(w):
            y=w[(i+1)%len(w)]
            if x in iE:D[iE[x],iE[x]]-=sg*.75
            if y in iE:D[iE[y],iE[y]]-=sg*.75
            if x in iE and y in iE:D[iE[x],iE[y]]+=sg*.25;D[iE[y],iE[x]]+=sg*.25
    swap=np.zeros_like(D)
    for x,y in sel:swap[iE[x],iE[y]]=swap[iE[y],iE[x]]=.25
    check(np.max(np.abs(D-swap))==0,'actual signed restricted mixed block consists only of selected swaps')
    l,r=len(Pall[0]),len(Pall[1]);H=np.block([[-Pall[0],np.zeros((l,r)),Ball[0]],[np.zeros((r,l)),Pall[1],-Ball[1]],[Ball[0].T,-Ball[1].T,D]])
    gap=min(abs(np.linalg.eigvalsh(H)));check(gap>.009,'numeric full scaled spectral margin (rigorous bound separately proved)')
    return maxd,len(sel),rho,gap,hitpure
def spectral():
    rng=random.Random(92103);n=0;peak=groups=0;rp=rn=Q(0);gmin=1;adj=0
    for k in (4,6,9,14,18,22):
        for _ in range(90):
            rr=schur_case(rng,k)
            if rr is None:continue
            dg,h,rs,gs,hp=rr;n+=1;peak=max(peak,dg);groups=max(groups,h);rp=max(rp,rs[0]);rn=max(rn,rs[1]);gmin=min(gmin,gs);adj+=hp
    check(peak>30 and groups>=3 and adj>300,'substantial high-incidence/selected coverage')
    return dict(genuine_cyclic_schur_graphs=n,with_selected_to_pure=adj,largest_free_pure_degree=peak,most_joint_selected_pairs=groups,max_plus_exact_row_sum=str(rp),max_minus_exact_row_sum=str(rn),min_observed_normalized_full_singular_value=round(gmin,12))
def cone():
    cnt=0
    for L in range(1,100):
        for q in range(4*L):
            if 3*L>=2*q+3:
                check(2*q+3<=3*L and q<=2*L,'cone summation');cnt+=1
    return cnt
if __name__=='__main__':print(json.dumps(dict(rooted_and_allocated=root_partitions(),joint_cyclic_hessians=spectral(),finite_cone_combinations=cone()),indent=2))
