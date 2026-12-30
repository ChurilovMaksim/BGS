#!/usr/bin/env python3
"""Exact finite partition-valued mixing, open allocation/clock checks, adverse analytic multipliers."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__:raise SystemExit("REFUSED: assertions disabled")
from itertools import permutations, product, combinations
from collections import Counter,defaultdict
from math import factorial,prod,comb,sqrt,sinh,sin,pi,atan
from fractions import Fraction as F
import numpy as np
import json

def canonical(x):
    d={};return tuple(d.setdefault(v,len(d)) for v in x)
def partitions(n):
    if n==0:yield ();return
    for p in partitions(n-1):
        for j in range(max(p,default=-1)+2):yield p+(j,)
def cycles(p):
    rem=set(range(len(p)));c=[]
    while rem:
        x=min(rem);u=[]
        while x in rem:u.append(x);rem.remove(x);x=p[x]
        c.append(u)
    return c
def relative(k):
    for tau in permutations(range(k)):
        if len(cycles(tau))==1:
            yield cycles(tuple((v-1)%k for v in tau))
def induce(initial,part):return canonical(tuple(part[v] for v in initial))
def schemat(k,shape,r):
    tag=tuple(i for i,l in enumerate(shape) for _ in range(l))
    ts=Counter(canonical(tuple(tag[j] for j in loc)) for loc in permutations(range(k),r))
    assert sum(ts.values())==factorial(k)//factorial(k-r)
    return ts
def masspoly(k,n):
    ch=[1]
    for j in range(1,k+1):
        zz=[F(0)]*(len(ch)+1)
        for t,v in enumerate(ch):zz[t]+=v;zz[t+1]+=F(v*j,n)
        ch=zz
    return {i-1:2*v*n/F(k*(k+1)) for i,v in enumerate(ch) if i%2}
def test():
    r=Counter();peakratio=0.
    for k in range(2,7):
        cyl=list(relative(k));sh=Counter(tuple(sorted(map(len,g))) for g in cyl)
        assert sum(sh.values())==factorial(k-1)
        S=list(partitions(k));idx={a:i for i,a in enumerate(S)}
        K=np.zeros((len(S),len(S)))
        for i,p in enumerate(S):
            l=max(p)+1;K[i,i]=1-comb(l,2)/comb(k,2)
            for x,y in combinations(range(l),2):K[i,idx[canonical(tuple(x if a==y else a for a in p))]]+=1/comb(k,2)
        assert np.max(abs(K.sum(axis=1)-1))<1e-12
        hcs={(p,j):schemat(k,p,j) for p in sh for j in range(1,k+1)}
        for n in (2,3,7,17,31):
            tot=sum(cnt*F(1,n)**(k-len(p)) for p,cnt in sh.items());poly=masspoly(k,n)
            by=Counter()
            for p,cnt in sh.items():by[k-len(p)]+=F(cnt,n**(k-len(p)))
            assert by==poly and sum(poly.values())==tot
            prob={p:F(cnt,n**(k-len(p)))/tot for p,cnt in sh.items()}
            row={}
            for j in range(1,k+1):
                rr=defaultdict(F)
                for shape,w in prob.items():
                    tab=hcs[shape,j];f=sum(tab.values())
                    for v,c in tab.items():rr[v]+=w*F(c,f)
                assert sum(rr.values())==1
                row[j]=rr
            T=np.zeros_like(K)
            for i,sp in enumerate(S):
                for v,w in row[max(sp)+1].items():T[i,idx[induce(sp,v)]]+=float(w)
                assert T[i,i]>=float(1/tot)-1e-12 and sum(T[i,j] for j,t in enumerate(S) if len(set(t))>len(set(sp)))==0
                r['exact_tagged_merger_stochastic_rows']+=1
            q=np.eye(len(S));g=np.zeros_like(K); expected=0
            for j in range(k):
                w=by[j]/tot if j in by else 0
                g+=float(w)*q;q=q@K;expected+=float(w)*comb(j,2)
            b=sum(float(w) for p,w in prob.items() if max(p)>=3)
            diff=np.max(np.sum(abs(T-g),axis=1));bound=2*b+8*expected/k
            assert diff<=bound+1e-11
            if bound>0:peakratio=max(peakratio,diff/bound)
            assert np.max(abs(T@np.linalg.solve(T,np.eye(len(S)))-np.eye(len(S))))<1e-10
            r['full_matrix_K_coupling_vs_all_partitions']+=1
            # All active-slot masks before symmetrizing representatives, exact support witness.
            for mask in range(1<<k):
                miss=set(j for j in range(k) if not(mask>>j&1)); delta=F(0);deg=F(0)
                for lc in cyl:
                    d=k-len(lc); wt=F(1,n**d)/tot;deg+=wt*d
                    dz=k-len(miss)-sum(any(j not in miss for j in b) for b in lc)
                    assert 0<=dz<=d
                    off=any(set(b)&miss for b in lc if len(b)>1)
                    if off:delta+=wt
                    else:assert dz==d
                assert delta<=F(2*len(miss),k)*deg
                r['arbitrary_fixed_representative_missing_slot_guards']+=1
            # Actual signed many-impulse complex phase response on all set partitions;
            # compute separately by explicit net impulse on each actual relative cycle.
            if k<=4:
                charges=tuple(list(range(1,k))+[-k*(k-1)//2]);spec=tuple((j*j+1)%4 for j in range(n))
                mu=lambda d:sum(1j**((v*d)%4) for v in spec)/n
                f=[]
                for p in S:
                    ds=[sum(v for j,v in enumerate(charges) if p[j]==i) for i in range(max(p)+1)]
                    f.append(prod(mu(z) for z in ds))
                y=T@np.asarray(f)
                for i,sp in enumerate(S):
                    counts=[sum(v for a,v in zip(sp,charges) if a==j) for j in range(max(sp)+1)]
                    ans=0j;chcost=sum(max(0,z) for z in charges);groupcost=sum(max(0,z) for z in counts)
                    assert groupcost<=chcost and sum(counts)==0
                    for lc in cyl:
                        scalarw=float(F(1,n)**(k-len(lc))/tot)
                        bks=0j;num=0
                        for place in permutations(range(k),len(counts)):
                            ds=[0]*k
                            for spot,d in zip(place,counts):ds[spot]=d
                            bks+=prod(mu(sum(ds[j] for j in c)) for c in lc);num+=1
                            r['explicit_many_impulse_calendars']+=1
                        ans+=scalarw*bks/num
                    assert abs(y[i]-ans)<1e-11;r['complex_many_impulse_operator_identities']+=1
    # Characteristic polynomial at imaginary argument evaluated by phase, high dimensions;
    # all zeros in question are bracketed directly, not inferred from matrix fitting.
    data=[]
    for x in (.4,1.2,2.6,pi,4.,7.):
        xerr=[]
        for n in (20000,320000,5120000):
            k=round(sqrt(2*x*n))
            angles=np.arange(1,k+1)/n
            def phase(v):return float(np.sum(np.arctan(angles*v)))
            lo=0;hi=3*pi/x+1
            assert phase(lo)<pi<phase(hi)
            for _ in range(60):
                mid=(lo+hi)/2
                if phase(mid)<pi:lo=mid
                else:hi=mid
            root=(lo+hi)/2;xe=k*(k+1)/(2*n);xerr.append(abs(root-pi/x));assert pi/xe-1e-12<=root<=pi/xe+(root**3)*sum(angles**3)/(3*xe)+1e-11
            if x!=pi:assert (root>1)==(x<pi)
            for t in (0.25,.5,.75,1,1.15):
                f=np.prod(1+angles);h=np.prod(1-angles);coef=(f-h)/2
                val=prod(np.sqrt(1+(angles*t)**2))*sin(phase(t))/(t*coef)
                assert abs(val-sin(x*t)/(t*sinh(x)))<.02;r['uniform_complex_defect_multiplier_probes']+=1
            r['first_imaginary_root_threshold_controls']+=1
        assert xerr[-1]<.02;data.append(xerr[-1])
    # Formal scalar reciprocal at normalized x: [u^(2m)] (u/sin u)>0.
    z=[F(1)]
    for j in range(1,40):
        z.append(-sum(F((-1)**i,factorial(2*i+1))*z[j-i] for i in range(1,j+1)))
        assert z[-1]>0 and sum(F((-1)**i,factorial(2*i+1))*z[j-i] for i in range(j+1))==0
        r['exact_reciprocal_amplification_coefficients']+=1
    return dict(result='PASS',**r,max_finite_comparison_ratio=round(peakratio,8),max_last_grid_first_zero_error=round(max(data),8))
if __name__=="__main__":print(json.dumps(test(),indent=2))
