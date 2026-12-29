#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations_with_replacement, product
from collections import defaultdict
import json
from math import pi
import numpy as np
from scipy.linalg import expm, expm_frechet

# Exact cyclic-consecutive-lift uniqueness, including coincident endpoints.
count_blocks=0; count_explicit=0
for period in range(2,7):
    for n in range(1,6):
        for angles in combinations_with_replacement(range(period),n):
            empirical=defaultdict(set)
            # Enumerate independently by shifts of individual tagged roots.
            for kvec in product((-1,0,1), repeat=n):
                lift=tuple(sorted(a+k*period for a,k in zip(angles,kvec)))
                if lift[-1]-lift[0] <= period:
                    empirical[sum(lift)].add(lift)
                    count_explicit+=1
            for tot,lifts in empirical.items():
                assert len(lifts)==1,(period,angles,tot,lifts)
                quotient,remainder=divmod(tot-sum(angles),period)
                assert remainder==0
                predicted=tuple(angles[(i+quotient)%n]+((i+quotient)//n)*period for i in range(n))
                assert next(iter(lifts))==predicted
                count_blocks+=1

# Direct finite tight-frame countermodel, packet Fourier and mask weights.
tight_cases=0; clock_cases=0; mark_cases=0
for L,q in ((3,5),(5,5),(5,7),(7,5)):
    N=L*q
    for k in (3,4,5):
        r=k-1
        assert r<=q
        roots=np.exp(2j*pi*np.repeat(np.arange(L),q)/L)
        n=N-r
        fourier=np.exp(2j*pi*np.arange(n)[:,None]*np.arange(n)[None,:]/n)/np.sqrt(n)
        frame=np.zeros((N,N*N),complex)
        frame[:r,:r*N]=np.repeat(np.eye(r),N,axis=1)
        frame[r:,r*N:]=np.repeat(fourier,N,axis=1)
        assert np.allclose((frame@frame.conj().T)/N,np.eye(N),atol=2e-13)
        p=np.abs(frame)**2
        assert np.allclose(p.sum(axis=0),1) and np.allclose(p.sum(axis=1),N)
        for h in range(1,L):
            coeff=roots**h@p
            assert np.allclose(coeff[:r*N],1,atol=2e-14)
            assert np.allclose(coeff[r*N:],-r/(N-r),atol=2e-14)
            assert abs(np.abs(coeff).mean()-2*r/N)<1e-14
            clock_cases+=1
        for i in range(r):
            marks=p[:,i*N:(i+1)*N].sum(axis=1)/N
            assert np.allclose(marks,np.eye(N)[:,i])
            mark_cases+=1
        assert N**(k-1)/N**(k-1)==1
        assert N**2*N**(k-2)/N**(k-1)==N
        tight_cases+=1

# Global determinant lift for a genuinely noncommuting analytic family, along
# many closed rectangular loops.  Sample ordinary eigensolver independently.
rng=np.random.default_rng(20261229)
loop_samples=0; duhamel_samples=0; derivative_samples=0; max_d=0.; max_diff=0.
for N in (3,5,7,9):
    for rep in range(5):
        def herm():
            A=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
            return (A+A.conj().T)/2/np.sqrt(N)
        B=np.array([herm(),herm(),herm()]); assert np.linalg.norm(B[0]@B[1]-B[1]@B[0])>1e-3
        initial=np.linspace(0,2*pi,N,endpoint=False)
        # Explicit repeated block at origin.
        if rep%2: initial[1]=initial[0]
        U=np.diag(np.exp(1j*initial)); A0=sum(initial)
        def family(s): return expm(1j*np.tensordot(s,B,axes=1)/N)@U
        def lift(s):
            phases=np.sort(np.angle(np.linalg.eigvals(family(s)))% (2*pi))
            target=A0+np.dot(s,np.real(np.trace(B,axis1=1,axis2=2)))/N
            cut=round((target-sum(phases))/(2*pi))
            out=np.array([phases[(i+cut)%N]+2*pi*((i+cut)//N) for i in range(N)])
            assert abs(sum(out)-target)<1e-11
            assert np.all(np.diff(out)>=-1e-13) and out[-1]-out[0]<=2*pi+1e-11
            return out
        s0=np.zeros(3); corners=[s0,[1,0,0],[1,1,1],[-1,1,1],[-1,0,0],s0]
        previous=lift(s0)
        for a,b in zip(corners,corners[1:]):
            a=np.array(a); b=np.array(b)
            for t in np.linspace(0,1,25)[1:]:
                s=a+t*(b-a); current=lift(s)
                assert np.max(abs(current-previous))<0.20
                previous=current; loop_samples+=1
        assert np.linalg.norm(previous-lift(s0))<1e-10
        for _ in range(4):
            s=rng.uniform(-1,1,size=3)
            H=np.tensordot(s,B,axes=1)
            W=family(s)
            for ell in range(3):
                deriv=expm_frechet(1j*H/N,1j*B[ell]/N,compute_expm=False)@U
                from numpy.polynomial.legendre import leggauss
                nodes,weights=leggauss(12)
                C=sum(w/2*expm(1j*(t+1)/2*H/N)@B[ell]@expm(-1j*(t+1)/2*H/N) for t,w in zip(nodes,weights))
                err=np.linalg.norm(deriv@W.conj().T-1j*C/N)
                assert err<1e-12
                max_d=max(max_d,err); duhamel_samples+=1
                eig,V=np.linalg.eig(W)
                idx=np.argsort(np.angle(eig)%(2*pi)); V=V[:,idx]
                cut=round((sum(lift(s))-sum(np.angle(eig)%(2*pi)))/(2*pi))
                vel=np.real(np.diag(V.conj().T@C@V))[(np.arange(N)+cut)%N]/N
                delta=np.eye(3)[ell]*1e-5
                numerical=(lift(s+delta)-lift(s-delta))/(2e-5)
                err=np.max(abs(vel-numerical)); max_diff=max(max_diff,err)
                assert err<1e-7
                derivative_samples+=1
print(json.dumps(dict(status='PASS',exact_lift_classes=count_blocks,explicit_shifted_lists=count_explicit,tight_frame_cases=tight_cases,short_clock_cases=clock_cases,mark_delta_cases=mark_cases,noncommuting_loop_samples=loop_samples,duhamel_samples=duhamel_samples,phase_velocity_samples=derivative_samples,max_duhamel_residual=max_d,max_phase_velocity_error=max_diff),indent=2))
