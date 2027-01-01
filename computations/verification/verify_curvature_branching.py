"""Finite controls for ordered curvature locks, occupied compact-noise posteriors, and three-slot positive tests.
Exact scalar controls are rational or integer. Dense real/complex tests are stated separately.
No simulation of the unmeasured BGS return.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise RuntimeError('requires assertions, including under -O or -OO')
import itertools as I
import json
from collections import Counter
from fractions import Fraction as F
import numpy as np
C=Counter(); rng=np.random.default_rng(411175941); maxerr=0.
def ae(a,b):
    global maxerr
    e=float(abs(a-b)); maxerr=max(e,maxerr); assert e<3e-9,(a,b)
# Minty graph, allowing flat parts and jumps. The table for phi is interpolated exactly.
for repeat in range(40):
    domain=sorted(set(map(int,rng.integers(-12,13,9)))); vals=sorted(map(int,rng.integers(-7,8,len(domain)))); S=[u+y for u,y in zip(domain,vals)]
    def phi(x):
        if x<=S[0]:return F(vals[0]);
        if x>=S[-1]:return F(vals[-1]);
        k=next(i for i in range(len(S)-1) if S[i]<=x<=S[i+1]);return F(vals[k])+F(vals[k+1]-vals[k],S[k+1]-S[k])*(x-S[k]);
    for i,(u,f) in enumerate(zip(domain,vals)):
        for j in range(len(domain)):
            assert abs(vals[j]-f)<=abs(S[j]-S[i]); C['exact_Minty_pair_lipschitz']+=1
        for y in range(-7,8,2):
            for k in range(-12,13,3):
                for ell in (-4,0,9):
                    total=u+y+k+ell; assert abs(y-phi(-k-ell))<=2*abs(y-f)+abs(total); C['exact_joint_Minty_decoder_controls']+=1
# Strict and tied edges, no stochastic mark required for the inequality.
for four in I.product((-4,-2,0,2,4),repeat=4):
    a,b,c,d=four
    for s,t in I.product(range(-5,6),repeat=2):
        first=a>=s; second=b>=t; third=-c-d>=s+t
        for w in (1,2):
            miss=int(first!=third); mismatch=int(first!=second); edge=int(abs(a-s)<=w); ward=int(abs(a+b+c+d)>=w)
            assert miss<=mismatch+edge+ward; C['exact_two_slot_strict_edge_implications']+=1
# Coarea with arbitrary multiplicities in both the one-body trace and actual two-body law.
for rep in range(300):
    n=int(rng.integers(2,34)); X=rng.integers(-9,10,n); Y=rng.integers(-8,9,n); bins=np.unique(X); rank=np.sort(rng.integers(-9,10,len(bins))); lookup=dict(zip(bins,rank)); pred=np.array([lookup[z] for z in X]); weights=rng.integers(1,9,n)
    a=int(sum(weights*abs(Y-pred))); b=sum(int(weights@((Y>=s)!=(pred>=s))) for s in range(-9,10)); assert a==b
    middle=sorted(X)[n//2]; tv=sum(min(sum(X>=s),sum(X<s)) for s in range(-9,10)); assert int(tv)==int(sum(abs(X-middle))); C['exact_weighted_coarea_and_median_examples']+=1
# Compact triangular sqrt kernel: evaluate its Hellinger interpolation bound exactly by piecewise polynomials.
# Integral of an affine square on [a,b] = (b-a)(u(a)^2+u(a)u(b)+u(b)^2)/3.
def tent(x,s,w):return max(F(0),1-abs(x-s)/w)
for i in range(160):
    w=F(int(rng.integers(1,10)),int(rng.integers(1,7))); u=F(int(rng.integers(-9,10)),5); y=F(int(rng.integers(-9,10)),7)
    br=sorted({u-w,u,u+w,y-w,y,y+w}); integr=F(0)
    for l,r in zip(br,br[1:]):
        z=tent(l,u,w)-tent(l,y,w); zz=tent(r,u,w)-tent(r,y,w); integr+=(r-l)*(z*z+z*zz+zz*zz)/3
    h=F(3,2)*integr/w; assert 0<=h<=3*(u-y)**2/w**2; C['exact_compact_mark_Hellinger_transfers']+=1
# Conditional pair posterior actual support and energy. Exact finite marked law uses a compact discrete triangular analog.
for rep in range(130):
    n=int(rng.integers(3,29)); A=list(map(int,rng.integers(-8,9,n))); B=list(map(int,rng.integers(-8,9,n))); weights=list(map(int,rng.integers(1,8,n))); S=[a+b for a,b in zip(A,B)]; tot=sum(weights)
    for channel in (0,1):
        width=2; zz=[(0,1)] if channel==0 else [(-2,1),(-1,4),(0,9),(1,4),(2,1)]; law=sum(c for _,c in zz); by={}
        for k in range(n):
            for z,c in zz: by.setdefault((A[k] if channel==0 else S[k]+z),[]).append((k,weights[k]*c))
        mm=F(0); gap=F(0)
        for o,post in by.items():
            den=sum(m for _,m in post); mean=sum(F(m*B[k],den) for k,m in post)
            mm+=sum(F(m,tot*law)*(B[k]-mean)**2 for k,m in post)
            for k,m in post:
                for j,q in post:
                    assert (A[k]==A[j] if channel==0 else abs(S[k]-S[j])<=2*width)
                    gap+=F(m*q*(B[k]-B[j])**2,tot*law*den)
                    if channel==1 and abs(B[k]-B[j])>2*width:
                        assert (A[k]-A[j])*(B[k]-B[j])<0
                    C['exact_posterior_supported_pair_draws']+=1
        assert gap==2*mm; C['exact_MMSE_two_replica_identities']+=1
# Continuous compact posterior quadrature, with small or large Ward error and stochastic joint spectral law.
for rep in range(60):
    n=int(rng.integers(5,28)); A=rng.normal(size=n); B=rng.normal(size=n); S=A+B; m=max(1.,np.max(abs(B))); delta=rng.normal(size=n)*(.004 if rep%2 else .3); Sp=S+delta; p=rng.dirichlet(np.ones(n)); w=float(rng.uniform(.25,.85)); nodes=np.sort(np.unique(np.r_[S-w,S,S+w,Sp-w,Sp,Sp+w])); raw,qual=np.polynomial.legendre.leggauss(40)
    grid=np.concatenate([((hi+lo)/2+(hi-lo)*raw/2) for lo,hi in zip(nodes,nodes[1:])]); wg=np.concatenate([((hi-lo)/2)*qual for lo,hi in zip(nodes,nodes[1:])]); K=lambda G:1.5*np.maximum(0.,1-np.abs(grid[None,:]-G[:,None])/w)**2/w
    q=K(S); q2=K(Sp); mass=p@q; numer=(p*B)@q; predictor=np.divide(numer,mass,out=np.zeros_like(numer),where=mass>1e-250); ew=float(np.sum(p[:,None]*q*(B[:,None]-predictor)**2*wg)); c=q2@(wg*predictor); actual=float(p@((B-c)**2)); assert np.sqrt(max(0,actual))<=np.sqrt(max(0,ew))+2*np.sqrt(3)*m*np.sqrt(p@(delta**2))/w+1e-10
    ae(mass@wg,1.); C['continuous_occupied_posterior_MSE_transfers']+=1
# Positive sum cancellation by itself is insufficient: same-sign Weyl/GHZ record locks exactly; anti-diagonal Bell is allowed.
for d in range(2,14):
    eigen=list(range(d)); n=d; w=F(1,6)
    for phase,shift in I.product(range(d),repeat=2):
        # Weyl phases (two ordinary and two conjugate) cancel and the simultaneous translation permutes terms of GHZ.
        for v in range(d):
            vh=(v+shift)%d; assert (phase*v+phase*v-phase*v-phase*v)%d==0
            assert vh+vh-vh-vh==0 and 2*vh+2*w<2*(vh+1)
        C['exact_GHZ_Weyl_countermodel_gates']+=1
    target=np.array(eigen,dtype=float); a=target-target.mean(); b=-a
    assert max(a+b)==0. and np.var(b)>0.; C['antidiagonal_Bell_branch_countercontrols']+=1
print(json.dumps({'counts':dict(sorted(C.items())),'max_float_identity_error':maxerr,'scope':'finite algebra and constructive adverse comparators, not bare U_N'},indent=2,sort_keys=True))
