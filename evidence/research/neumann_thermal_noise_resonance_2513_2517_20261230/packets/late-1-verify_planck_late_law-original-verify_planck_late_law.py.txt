#!/usr/bin/env python3
"""Finite determinant, positive profile, dust and small-ball controls; no BGS statistics."""
if not __debug__:raise RuntimeError('No optimized verifier mode.')
import itertools as it,json,math
from collections import Counter
import numpy as np
from scipy.special import j0
rng=np.random.default_rng(89309);counter=Counter()
def ck(v,k):
    if not bool(v):raise AssertionError(k)
    counter[k]+=1
def near(x,y,t=1e-10):return np.max(abs(x-y))<=t*(1+max(np.max(abs(x)),np.max(abs(y))))
def e(x):return np.exp(2j*np.pi*x)
def yn(n):
    v=rng.normal(size=(min(3,n),n))+1j*rng.normal(size=(min(3,n),n));v/=np.linalg.norm(v)
    H=v.conj().T@v;th=rng.uniform(size=n)
    ks=[]
    for wt,j in [([1.],[0]),([.1,.15,.75],[-2,1,7]),([.4,.6],[5,11])]:
        K=sum(w*e(-d*th[:,None])*H*e(d*th[None,:]) for w,d in zip(wt,j))
        ck(near(np.diag(K),np.diag(H)) and np.linalg.eigvalsh(K)[0]>=-1e-10,'profile_diagonal_fixed_positive')
        ks.append(K)
    for s in ([.7,.45,.2],[1,0,0],[0,2,1],[.03,.02,.1]):
        S=sum(t*K for t,K in zip(s,ks));sg=np.linalg.eigvalsh(S)
        ck(near(np.prod(1+sg),np.linalg.det(np.eye(n)+S)),'noncommuting_joint_determinant')
        if n<=5:
            z=e(np.array(list(it.product(range(9),repeat=n)))/9)
            x=np.einsum('ri,ij,rj->r',z.conj(),S,z).real
            l=np.mean(np.exp(-x));l0=np.prod(1+sg)**-1
            ck(abs(l-l0)<4*sum(s)**2*np.sum(np.diag(H).real**2),'finite_circular_vs_Gaussian_composite_fourth_bound')
    ck(np.linalg.norm(ks[1]@ks[0]-ks[0]@ks[1])>1e-5,'noncommuting_profiles_genuine')
for n in (3,4,5,11):yn(n)
for n in (8,16,32,64):
    for w in ([.4,.2],[.7],[.3,.12,.08],[]):
        remain=1-sum(w)
        lam=np.array(list(w)+[remain/(n-len(w))]*(n-len(w)))
        for s in (.13,1.,2.,3.):
            a=np.prod(1+s*lam)**-1;b=math.exp(-s*remain)/math.prod(1+s*np.array(w))
            ck(a>=b-1e-12 and math.log(a/b)<=s*s*(remain/(n-len(w)))/2+1e-12,'spectral_escape_is_constant_not_lost_mass')
for r in np.linspace(0,1,65):
    phase=np.linspace(0,2*np.pi,2048,endpoint=False)
    ck(abs(complex(np.mean(np.exp(1j*r*np.cos(phase))))-j0(r))<1e-13 and j0(r)<=math.exp(-r*r/6)+1e-15 and j0(r)>0,'Bessel_local_sign_and_quadratic_envelope')
for j in range(10,201,3):
    diag=rng.exponential(size=j);diag/=diag.sum();d=diag.max()
    for c in (1,1.3,4.,13.):
        u=c*d; ck(np.exp(-u/diag).sum()<=(np.exp(-u/d)/d)*(1+1e-14),'correlated_projection_union_bound_no_independence')
    s=1/(16*d*math.log(2/d));ck(np.exp(-1/(4*s*d))/d<=d**3/16*(1+1e-13),'small_ball_cutoff_exact_balance')
print(json.dumps({'scope':'finite deterministic quadratures, determinant arithmetic and singular examples, not unshifted BGS','controls':dict(sorted(counter.items())),'total':sum(counter.values())},sort_keys=True,indent=2))
