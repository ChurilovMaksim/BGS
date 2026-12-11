#!/usr/bin/env python3
"""Exact finite algebra for phase-coverage/recurrence constants and proper-subgroup guards."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from itertools import product
from math import gcd
from pathlib import Path
from decimal import Decimal, localcontext
import json
HERE=Path(__file__).parent

def dec(x):
    with localcontext() as c:
        c.prec=27
        return str(Decimal(x.numerator)/Decimal(x.denominator))

def check_smoothing():
    out=[]
    for K in range(2,38):
        f={j:Q(K-abs(j),K) for j in range(1-K,K)}
        c=lambda a:sum(z*f.get(j-a,0) for j,z in f.items())
        assert c(0)==Q(2*K*K+1,3*K) and c(1)/c(0)==1-Q(3,2*K*K+1)
        out.append(K)
    return len(out)
def grids():
    # Finite rank-one groups with arithmetic correlations beyond the claimed bands;
    # every occupancy count, including endpoint choices, is an actual exact finite sum.
    ans=[];cases=0
    for q,vec,K in [(223,(1,15),6),(257,(1,16),7),(1231,(1,11,121),3)]:
        n=len(vec);r=n*K
        for h in product(range(-r,r+1),repeat=n):
            if 0<sum(map(abs,h))<=r: assert sum(x*y for x,y in zip(h,vec))%q
        assert gcd(q,*vec)==1
        e=Q(1,K+1);count=0
        for j in range(39):
            starts=[(39*j+11*i+5)%q for i in range(n)]
            ws=[max(1,(q*(4+i+j)//(7+i+j) if j%3 else (23*j+53*i+7)%q)) for i in range(n)]
            w=[Q(b,q) for b in ws];u=Q(1);ss=Q(0)
            for x in w:u*=x+e;ss+=2*e/(x+e)
            for closed in [False,True]:
                z=sum(all(((a*k-s)%q<=b if closed else (a*k-s)%q<b) for a,s,b in zip(vec,starts,ws)) for k in range(q))
                assert u*(1-ss)<=Q(z,q)<=u;count+=1
        ans.append(dict(cyclic_order=q,vector=vec,d=n,bandwidth=r,box_cases=count));cases+=count
    # Deliberately proper 2D subgroup with one forbidden higher relation and an aligned Hessian test.
    q=257;v=(1,16);K=3;coeff={j:Q(K-abs(j),K) for j in range(1-K,K)}
    G={j:sum(x*coeff.get(j-i,0) for i,x in coeff.items()) for j in range(2-2*K,2*K-1)}
    G={k:x/G[0] for k,x in G.items()};ex=[Q(2,7),Q(3,14),Q(4,11)];P=[(0,0),(1,0),(0,1)]
    for sgn in [(1,1),(1,-1),(-1,1),(-1,-1)]:
        E=Q(0)
        for k,a in G.items():
            for l,b in G.items():
                for (i,u),(j,w) in product(enumerate(P),repeat=2):
                    if (k+u[0]-w[0]+16*(l+u[1]-w[1]))%q==0:
                        E+=a*b*sgn[0]**(abs(k)%2)*sgn[1]**(abs(l)%2)*ex[i]*ex[j]
        lam=1-Q(3,2*K*K+1);ref=(ex[0]+lam*(sgn[0]*ex[1]+sgn[1]*ex[2]))**2+(1-lam*lam)*(ex[1]**2+ex[2]**2)
        assert E==ref
    return dict(cases=cases,grids=ans,exact_phase_extremal_identities=4)
def run():
    prev=json.load(open(HERE.parent.parent/'evidence'/'executions'/'20261211'/'native-literal-joint-clock'/'native_pinned_joint_phase_law.json'));delta=Q(1,10**69);D={};ret={}
    for tag,n,t in [('joint',73,15),('third_relative',64,18)]:
        H=int(prev['exact_lattice_certificates'][tag]['l1_exclusion_through']);K=H//(2*n);w=Q(1,10**t);e=Q(1,K+1);M=10**3120
        assert n*K<=H//2 and 2*n*(K-1)+2<=H
        eta=Q((2*K+1)**n*10**1680,28*M*H);R=((w+e)/w)**n;S=2*n*e/(w+e);lo=R*(1-S-eta*(1+S));hi=R*(1+eta)
        if n==64:assert eta<Q(11,10**36) and Q(9942,10000)<lo<hi<Q(10057,10000)
        else: assert eta<Q(15,10**67) and Q(9890,10000)<lo<hi<Q(10109,10000)
        D[tag]=dict(dimension_count=n,H=str(H),K=str(K),arc_normalized_width='1e-'+str(t),full_Haar_box_mass='1e-'+str(t*n),relative_finite_lower=dec(lo),relative_finite_upper=dec(hi),finite_fourier_factor=dec(eta))
        if n==64:
            a=Q(1,7);b=Q(3,14);Y=(a+n*b)**2;lam=1-Q(3,2*K*K+1);et=Y-(a+lam*n*b)**2-n*b*b*(1-lam*lam)+delta;eb=(a*(1-lam))**2+n*b*b*(1-lam*lam)+delta;bt=(a+n*b)*n*b*Q(22,7)**2*w*w+delta
            assert et<Q(4407,10**45) and eb<Q(6921,10**47) and bt<Q(1878,10**36) and Y==Q(9409,49)
            ret.update(energy_flat_upper_edge=str(Y),upper_edge_error=dec(et),lower_edge_error=dec(eb),rare_aligned_box_edge_error=dec(bt))
        else:
            assert 17321**2>3*10000**2
            raw=Q(17321,10000)*56/K+delta;anch=Q(17321,10000)*552/K+delta
            assert raw<Q(144,10**19) and anch<Q(142,10**18)
            ret.update(raw_Hausdorff_bound=dec(raw),anchored_Hausdorff_bound=dec(anch))
    return dict(input_ledger='native_pinned_joint_phase_law.json',all_start_length='1e3120 progression steps',frequency=D,support=ret,exact_triangular_kernel_durations=check_smoothing(),independent_small_proper_group_checks=grids())
if __name__=='__main__':print(json.dumps(run(),indent=2))
