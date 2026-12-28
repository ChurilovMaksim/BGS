#!/usr/bin/env python3
"""Independent exact Gaussian-integer path/force replay, cyclic time-varying gate checks. No asymptotic simulated."""
from itertools import product
from math import gcd,isqrt
from collections import defaultdict,Counter
import numpy as np
import json
if not __debug__: raise RuntimeError("fail closed: run without -O/-OO")
c=Counter()
def ck(b,k):
    if not b: raise ValueError(k)
    c[k]+=1
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def sub(x,y): return (x[0]-y[0],x[1]-y[1])
def cj(x): return (x[0],-x[1])
zero=(0,0); one=(1,0); phases=[(1,0),(0,1),(-1,0),(0,-1)]
def house(v):
    a=sum(x*x for x in v)
    return [[a*(i==j)-2*x*y for j,y in enumerate(v)] for i,x in enumerate(v)],a
def model(n):
    A,a=house(list(range(1,n+1))); B,b=house([1+((2*i+1)%n) for i in range(n)])
    U=[[mul((sum(A[x][k]*B[k][y] for k in range(n)),0),phases[(x+2*y)%4]) for y in range(n)] for x in range(n)]
    for x,y in product(range(n),repeat=2):
        t=zero
        for z in range(n):t=add(t,mul(U[x][z],cj(U[y][z])))
        ck(t==((a*b)**2*int(x==y),0),"exact_gaussian_integer_unitary")
    return U,a*b
def L(d,n):return tuple((6*v-d[i-1]-d[(i+1)%len(d)])%n for i,v in enumerate(d))
def mob(d):
    out=1;i=2
    while i*i<=d:
        if d%i==0:
            d//=i;out=-out
            if d%i==0:return 0
        i+=1
    return -out if d>1 else out
def primitive(d):
    m=len(d);return all(any(d[i]!=d[(i+h)%m] for i in range(m)) for h in range(1,m) if m%h==0)
def graph(n,t):
    p=list(range(n));i=t%n;j=(t+1+t//n)%n
    if t%3:p[i],p[j]=p[j],p[i]
    return set(enumerate(p))
for n,m in [(3,1),(3,2),(3,3),(3,4),(5,2),(5,3)]:
    U,den=model(n); labels=list(product(range(n),repeat=2))
    for mode in ('sparse','permutation'):
        sites=[[(x,y) for x,y in labels if (x==y or ((x+2*y+2*t)%n==0 and (x+t)%3!=0))] if mode=='sparse' else sorted(graph(n,t)) for t in range(m)]
        f=defaultdict(lambda:zero); nonid=defaultdict(lambda:zero); diag=zero
        # Explicit independent positive-minus-negative words with finite physical recurrence.
        for x in product(range(n),repeat=m):
            for y in product(range(n),repeat=m):
                if any((x[t],y[t]) not in sites[t] for t in range(m)):continue
                value=one
                for t in range(m):
                    u=(t+1)%m; value=mul(value,mul(U[x[u]][x[t]],cj(U[y[u]][y[t]])))
                d=tuple((a-b)%n for a,b in zip(y,x)); r=L(d,n)
                f[r]=add(f[r],value)
                if x==y:diag=add(diag,value)
                else:nonid[r]=add(nonid[r],value)
        if m<=3:tilts=list(product(range(n),repeat=m))
        else:tilts=[(0,0,0,0),(1,0,1,2),(2,1,2,0),(0,2,1,1)]
        vals=[]
        for v in tilts:
            e=L(v,n); buckets=[zero]*n
            for r,am in f.items():
                a=sum(x*y for x,y in zip(r,v))%n;buckets[a]=add(buckets[a],am)
            dp=[zero]*n
            for start in sites[0]:
                live={(start,0):one}
                for t in range(m):
                    u=(t+1)%m; nxt=defaultdict(lambda:zero)
                    for ((x,y),a),amp in live.items():
                        b=(a+e[t]*(y-x))%n
                        for z,w in sites[u]:
                            step=mul(U[z][x],cj(U[w][y])); key=((z,w),b)
                            nxt[key]=add(nxt[key],mul(amp,step))
                    live=nxt
                for a in range(n):dp[a]=add(dp[a],live.get((start,a),zero))
            ck(buckets==dp,"exact_moving_group_ring_tilted_transfer")
            explicit_nonid=[zero]*n
            for r,am in nonid.items():
                a=sum(x*y for x,y in zip(r,v))%n
                explicit_nonid[a]=add(explicit_nonid[a],am)
            ck(explicit_nonid==[sub(b,diag) if j==0 else b for j,b in enumerate(dp)],"nonidentity_subtraction_exact")
            vals.append(sum(complex(*a)*np.exp(2j*np.pi*j/n) for j,a in enumerate(buckets))/den**(2*m))
        if m<=3:
            er=sum(abs(complex(*a)/den**(2*m))**2 for a in f.values())
            ck(abs(np.mean(np.abs(vals)**2)-er)<1e-10,"full_normalized_force_parseval")
        for r in product(range(n),repeat=m):
            lhs=sum(mob(m//p)*all(r[i]==r[(i+p)%m] for i in range(m)) for p in range(1,m+1) if m%p==0)
            ck(lhs==primitive(r),"exact_force_period_mobius")
# Literal small force threshold; large odd arithmetic only, no matrix at that dimension.
N=10**80+1
for m in range(1,81):
    d=[(11*t*t+5*t+4*m)%91-45 for t in range(m)]
    rr=[6*d[t]-d[t-1]-d[(t+1)%m] for t in range(m)]
    hm=gcd(4,3**m-1)
    ck(all(9*abs(x)*10**75<N for x in d) and all(abs(x)*10**75<N for x in rr),"literal_clean_nowrap")
    ck(sum(3**(m-t)*v for t,v in enumerate(rr))%hm==0,"integer_deck_vanishes")
ck((6*4-(-4)-(-4))%9 != 6*4-(-4)-(-4),"non_small_displacements_wrap_negative_control")
# Independently expand the actual 2^m cyclic slow/fast sector trace on moving permutations.
for n in (11,19,29):
    j=np.arange(n)
    U=np.exp(2j*np.pi*(j[:,None]*j[None,:]+j[:,None]**2+3*j[None,:])/n)/np.sqrt(n)
    B=np.abs(U)**2
    for m in (1,2,5,7):
        ps=[];e=[];P=[];S=[]
        for t in range(m):
            perm=np.arange(n)
            if (t+m)%4!=0:
                x=(3*t+1)%n;y=(x+1+t%n)%n
                perm[x],perm[y]=perm[y],perm[x]
            ps.append(perm); moved=perm!=np.arange(n);S.append(moved)
            slow=(~moved).astype(float);slow/=np.linalg.norm(slow);e.append(slow);P.append(np.outer(slow,slow))
        T=[];A=[];alls=1
        for t in range(m):
            u=(t+1)%m; phase=np.exp(2j*np.pi*(t+2)*(ps[t]-j)/n)
            T.append(U*np.conj(U[np.ix_(ps[u],ps[t])])*phase[None,:])
            A.append((~S[u])[:,None]*B*((~S[t])[None,:]))
            a=np.vdot(e[u],T[-1]@e[t])
            p=S[t].mean();q=S[u].mean(); w=B[np.ix_(S[u],S[t])].sum()/n
            ck(abs(a-(1-p-q+w)/np.sqrt((1-p)*(1-q)))<1e-12,"true_moving_slow_scalar")
            ck(np.linalg.norm((np.eye(n)-P[u])@T[-1]@e[t])<=3*p+1e-12 and
               np.linalg.norm(e[u]@T[-1]@(np.eye(n)-P[t]))<=3*q+1e-12,"asymmetric_rare_leg_cost")
            alls*=a
        def tr(ops):
            w=np.eye(n,dtype=complex)
            for op in ops:w=op@w
            return np.trace(w)
        ck(abs(tr(A)-np.prod([1-s.mean() for s in S]))<1e-12,"exact_flat_diagonal_avoid_background")
        mixed=allfast=allslow=0j
        for pat in product((False,True),repeat=m):
            z=tr([(np.eye(n)-P[(t+1)%m] if pat[(t+1)%m] else P[(t+1)%m])@T[t] for t in range(m)])
            if all(pat): allfast+=z
            elif not any(pat): allslow+=z
            else:
                mixed+=z
                st=[t for t in range(m) if not pat[t] and pat[(t+1)%m]]
                ck(len(st)>0 and sum(pat)<=m-1,"proper_cyclic_run_includes_single_slow_seam")
        ck(abs(allslow-alls)<1e-11 and abs(allslow+allfast+mixed-tr(T))<1e-10,"all_time_dependent_sector_traces")
print(json.dumps({"pass":True,"checks":dict(c),"scope":"exact finite mask/force algebra and sliced moving traces; no true large-N value of residual asserted"},sort_keys=True))
