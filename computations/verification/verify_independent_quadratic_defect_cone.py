#!/usr/bin/env python3
"""Independent finite tests for rare-cloud recession, complete-positive cyclic motifs and a signed spectral test."""
import numpy as np
from fractions import Fraction as F
import itertools, os, math, json
from collections import Counter
if not __debug__ or os.environ.get('PYTHONOPTIMIZE','') not in ('','0'):
    raise SystemExit('refuses optimization')
def check(v):
    if not v:raise AssertionError('independent pair defect test failed')
C=Counter();rng=np.random.default_rng(413883);H=np.ones((5,5),dtype=int)
for j in range(5):H[j,(j+1)%5]=H[(j+1)%5,j]=-1
# Exact cyclic translated-window identity with raw multiplicities and nonlinear tail censor.
for P in (13,24,81):
    n=rng.integers(0,5,P,dtype=int); gam=[sum(n[x]*n[(x+s)%P] for x in range(P)) for s in range(-P+1,P)]
    for L in (3,5,7):
        rare=np.zeros(2*L-1,dtype='int64');ordinary=rare.copy()
        for a in range(P):
            v=[n[(a+j)%P] for j in range(L)]
            f=np.correlate(v,v,'full');(rare if sum(v)>2*L else ordinary)[:]+=f
        for t in range(1-L,L):
            check(rare[t+L-1]+ordinary[t+L-1]==(L-abs(t))*gam[t+P-1]);C['entire_censored_window_difference_profile']+=1
# Independently recover the signed pentagon witness by checking vHv from sparse clique merges, not a min subtraction.
for v0 in itertools.product(range(6),repeat=5):
    v=np.array(v0);cost=v@H@v;check(cost>=0)
    # fixing the sum, any two nonneighbors with both positive can be collapsed onto the one with larger edge-neighbor mass.
    b=v.copy()
    for _ in range(6):
        ij=next(((i,j) for i in range(5) for j in range(i+1,5) if b[i] and b[j] and (i-j)%5 in (2,3)),None)
        if ij is None:break
        i,j=ij;w=b[(i-1)%5]+b[(i+1)%5];u=b[(j-1)%5]+b[(j+1)%5]
        if w<u:i,j=j,i
        b[i]+=b[j];b[j]=0
    check(b@H@b<=cost and b@H@b>=0);C['independent_exact_pentagon_clique_collapses']+=1
# Cauchy--Schwarz/copositive restriction for every finite disjoint motif and cyclic periodization.
for q in range(2,10):
    for rep in range(14):
        v=rng.integers(0,5,(3,q));M=np.zeros((q,q),dtype=int)
        for t in range(q):
            a=np.roll(v,t,axis=1);M+=a.T@a
        for i,j in itertools.product(range(q),repeat=2):
            check(M[i,j]==sum(np.dot(v[:,k],v[:,(k+j-i)%q]) for k in range(q)));C['finite_incidence_Gram_coordinates']+=1
        L=13;long=np.tile(v,(1,L))
        for t in range(q+3):
            s=sum(np.dot(x[:q*L-t],x[t:]) for x in long)
            check(0<=L*M[0,t%q]-s<=t*3*16);C['finite_period_boundary_controls']+=1
# A positive spatial/Fourier, non-CP example and exact CP endpoints as cyclic Gram matrices.
for den in (15,35,55):
    for num in range(den):
        b=F(num,den);M=[[F(1) if i==j else b if (i-j)%5 in (1,4) else F() for j in range(5)] for i in range(5)]
        wit=sum(H[i,j]*M[i][j] for i,j in itertools.product(range(5),repeat=2));check(wit==5-10*b)
        if 2*b<=1:
            for i,j in itertools.product(range(5),repeat=2):
                direct=(1-2*b)*(i==j)+b*sum((i in (t,(t+1)%5))*(j in (t,(t+1)%5)) for t in range(5))
                check(M[i][j]==direct)
        eig=np.linalg.eigvalsh(np.array(M,dtype=float));check((min(eig)>-1e-12)==(b*b+b<=1))
        C['exact_motif_construction_or_copositive_violation']+=1
# Frequency readout with actual finite P-point sets and approximately compact tent counts, same center for all five channels.
for P in (31,59,101):
    for rep in range(14):
        x=rng.integers(0,P,size=P);v=np.bincount(x,minlength=P);w=np.zeros(P);w[[0,1,P-1]]=[2,1,1]
        a=np.convolve(np.r_[v,v,v],np.array([1,2,1]),mode='same')[P:2*P]
        Z=np.array([np.roll(a,-j) for j in range(5)]);physical=np.sum(Z*(H@Z))/P
        tr=np.fft.fft(v);f=np.fft.fft(w);t=np.arange(P)*2*np.pi/P
        h=abs(sum(np.exp(1j*j*t) for j in range(5)))**2-4*(4*np.cos(t)+np.cos(4*t))
        spectral=np.dot(abs(f*tr)**2,h)/P**2
        check(abs(physical-spectral)<1e-8 and physical>=0)
        C['actual_signed_five_channel_discrete_clocks']+=P
print(json.dumps(dict(**C,status='PASS'),sort_keys=True,indent=2))
