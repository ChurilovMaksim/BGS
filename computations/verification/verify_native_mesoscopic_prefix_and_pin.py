#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product,combinations,permutations
from fractions import Fraction as F
import math,json,io,contextlib,runpy,pathlib
import numpy as np
import scipy.linalg as sla
import scipy.special as sp
import mpmath as mp
rng=np.random.default_rng(69281)
# Quantile/CDF exact identity, including coincident and wrap-adjacent positions.
quant=0
for N in range(1,32):
    for _ in range(12):
        x=sorted(F(int(t),7) for t in rng.integers(0,7*N,N));edges=[F(0),*x,F(N)]
        cdf=sum(((b-i)**3-(a-i)**3)/3 for i,(a,b) in enumerate(zip(edges,edges[1:])))
        rms=sum((v-F(2*i+1,2))**2 for i,v in enumerate(x));assert cdf==rms+F(N,12);quant+=1
# Exact independent heat ODE on all partitions of k (normalized-trace splitting AND joining).
def parts(k,m=1):
    if k==0:yield ()
    for u in range(m,k+1):
        for p in parts(k-u,u):yield (u,)+p
checks=neg=0
for k in range(1,15):
    ps=list(parts(k));ix={p:i for i,p in enumerate(ps)}
    for N in [k,2*k,5*k,11*k]:
        A=-.5*k*np.eye(len(ps))
        for ind,p in enumerate(ps):
            for i,a in enumerate(p):
                rem=list(p);rem.pop(i)
                for b in range(1,a):A[ind,ix[tuple(sorted(rem+[b,a-b]))]]-=a/2
                for j in range(i+1,len(p)):
                    rr=list(p);c=rr.pop(j);rr.pop(i);A[ind,ix[tuple(sorted(rr+[a+c]))]]-=a*c/N**2
        for T in [.07,.4,1.3,2.1,4.2]:
            H=sla.expm((T/k)*A);z=H[ix[k,],ix[k,]];ratio=math.sinh(k*T/(2*N))/(k*math.sinh(T/(2*N)));expected=math.exp(-T/2)*ratio
            assert abs(z-expected)<3e-13 and z>=math.exp(-T/2)-1e-14
            if k>1:
                # Nonvanishing lower traces: the all-at-one input must not in general obey the isolated-mode formula.
                wrong=H[ix[k,]].sum();neg+=abs(wrong-expected)>1e-6
            checks+=1
# Circle-Q_N expected quadratic matching via direct compression of the Fourier projection in every interval.
matched=0
xg,wg=np.polynomial.legendre.leggauss(120)
for N in range(1,35):
    J=np.arange(N);d=J[:,None]-J[None,:];v=(xg+1)*N/2;tot=0
    for z,wt in zip(v,wg):
        T=z/N*np.sinc(d*z/N)*np.exp(1j*np.pi*d*z/N);tot+=wt*(z-np.sum(abs(T)**2))/2
    exact=(sum(1/j for j in range(1,N+1))+N*(np.pi**2/6-sum(1/j**2 for j in range(1,N+1))))/np.pi**2
    assert abs(exact-tot)<3e-12 and exact-1/12>=0;matched+=1
# Source-resolved, genuinely literal U3 and U3^4 recurrence; reuse only high-precision frozen construction.
with contextlib.redirect_stdout(io.StringIO()): baseline=runpy.run_path(str(pathlib.Path(__file__).with_name('verify_native_three_dyson_fisher.py')))
lams=baseline['lams'];mp.mp.dps=135
ps=list(permutations(range(3)));sg=[(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3)) for p in ps]
base=(-1,0,1)
def rooted_count(n,K,g,t,ofs=(.28,.67)):
    z=[v**n for v in lams];e1=sum(z);e2=z[0]*z[1]+z[0]*z[2]+z[1]*z[2];e3=math.prod(z);h=[mp.mpc(1)]
    for j in range(1,2*K+2):h.append(e1*h[j-1]-(e2*h[j-2] if j>=2 else 0)+(e3*h[j-3] if j>=3 else 0))
    coeff=np.zeros((2,g,g),complex)
    for k in combinations(range(-K,K+1),3):
        if sum(k):continue
        a=k[2]-k[0]-2;b=k[1]-k[0]-1;char=(e3**(k[0]+1))*(h[a]*h[b]-(h[a+1]*h[b-1] if b else 0));
        scaled=complex(mp.conj(char))*np.exp(-(2*np.pi**2*t/9)*(sum(u*u for u in k)-2))
        ks=np.array([[k[j] for j in p] for p in ps]);ph=np.array(sg)*np.exp(2j*np.pi*(ks[:,:2]@ofs)/g);ii=tuple(ks[:,:2].T%g)
        coeff[1][ii]+=scaled*ph
        if k==base:coeff[0][ii]+=ph
    A,W=np.fft.ifft2(coeff)*g*g;P=(A.conj()*W).real/6
    assert abs(P.mean()-1)<2e-12 and P.min()>-3e-13
    x,y=np.meshgrid(3*(np.arange(g)+ofs[0])/g,3*(np.arange(g)+ofs[1])/g,indexing='ij');X=np.stack([x,y,np.zeros_like(x)],axis=-1)
    ev=np.sort(np.concatenate([X,(X-1)%3],axis=-1),axis=-1);width=(np.roll(ev,-1,axis=-1)-ev)%3;mid=(ev+width/2)%3
    counts=((X[...,None,:]-mid[...,None])%3<1).sum(axis=-1);prob=np.array([(P*(width*(counts==i)).sum(axis=-1)/3).mean() for i in range(4)])
    assert np.min(prob)>-1e-12 and abs(prob.sum()-1)<2e-12 and abs(prob@np.arange(4)-1)<2e-12
    return prob
rows=[]
for t in [.045,.081,.13]:
    for m in [1,4]:
        a=rooted_count(m,16,95,t);b=rooted_count(m,19,161,t,(.12,.73));c=rooted_count(m,23,239,t,(.34,.81))
        assert np.max(abs(a-c))<.001 and np.max(abs(b-c))<.0004
        rows.append({'physical_power':m,'microscopic_age':t,'mean_rooted_unit_count_cubed':float('%.8f'%(c@(np.arange(4)**3))),'note':'finite true U3; separated continuous root integrated exactly within each quadrature fixture'});
assert rows[1]['mean_rooted_unit_count_cubed']>rows[0]['mean_rooted_unit_count_cubed']
print(json.dumps({'exact_quantile_identity':quant,'CUE_expected_squared_grid_distance':matched,'independent_all_partition_heat_ODE_vs_closed_form':checks,'detected_nonzero_lower_modes_countercontrols':int(neg),'actual_U3_and_U3_fourth_common_origin_count_controls':rows},sort_keys=True,indent=2))
