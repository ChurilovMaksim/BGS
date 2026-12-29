#!/usr/bin/env python3
"""Finite controls for the matrix Cayley strip, reflection, and isolated atom.
Not a simulation of a limiting Sine2 law or an analytic continuation proof.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import json, math
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(625043)
ct=0; derivatives=0; paired=0; inverse_counter=0; maxerr=0.; poisson=0; laplace=0
for n in (2,3,7,13,41):
    for _ in range(5):
        H=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)); A=(H+H.conj().T)/2
        A=A/max(1,np.linalg.norm(A,2)); U=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))[0]
        eye=np.eye(n); opts=[(s,z) for s in (0.,.21*n,.93*n) for z in (.12+.19j,-.7+.61j)]
        for s,z in opts:
            def read(h):
                C=np.exp(2j*np.pi*(s+z)/n)*U.conj().T@expm(-1j*h*A/n)
                K=np.linalg.solve((eye-C).T,(eye+C).T).T
                F=1j*np.pi*np.trace(K)/n; B=(F-1j*np.pi)/(F+1j*np.pi)
                return C,K,F,B
            for h in (-1.3,0.,.9,.2+.65j,-.3-.5j):
                C,K,F,B=read(h); bound=np.exp((-2*np.pi*z.imag+abs(h.imag if isinstance(h,complex) else 0))/n)
                assert np.linalg.norm(C,2)<=bound+1e-12 and bound<1
                lhs=(K+K.conj().T)/2; R=eye-C; rhs=np.linalg.solve(R.conj().T,eye-C.conj().T@C)@np.linalg.inv(R)
                err=np.linalg.norm(lhs-rhs,2); maxerr=max(maxerr,float(err)); assert err<2e-10 and np.linalg.eigvalsh(lhs).min()>0
                assert F.imag>0 and abs(B)<1
                if not isinstance(h,complex):
                    vals=np.linalg.eigvals(expm(1j*h*A/n)@U); c=np.exp(2j*np.pi*(s+z)/n)/vals
                    assert abs(F-1j*np.pi*np.mean((1+c)/(1-c)))<2e-10; paired+=1
                    # Independent periodized Poisson formula in unfolded coordinates.
                    unfolded=np.angle(vals)*n/(2*np.pi)-s-z.real
                    exact=(np.pi/n)*np.sum(np.sinh(2*np.pi*z.imag/n)/(np.cosh(2*np.pi*z.imag/n)-np.cos(2*np.pi*unfolded/n)))
                    assert abs(exact-F.imag)<2e-10;poisson+=1
                else:
                    wrong=np.exp(2j*np.pi*(s+z)/n)*(expm(1j*h*A/n)@U).conj().T
                    assert np.linalg.norm(C-wrong)>1e-5; inverse_counter+=1
                left=read(h)[2];right=np.conj(read(np.conj(h))[2]);G=np.exp(1j*.7*(left-right));assert abs(G)<=1+1e-14
                if not isinstance(h,complex): assert abs(G-np.exp(-1.4*left.imag))<2e-14
                laplace+=1;ct+=1
            def mix(h):return read(h)[3]**2*np.conj(read(np.conj(h))[3])**3
            h=.1+.09j; eps=1e-5
            d1=(mix(h+eps)-mix(h-eps))/(2*eps);d2=(mix(h+1j*eps)-mix(h-1j*eps))/(2j*eps)
            assert abs(d1-d2)<2e-7;derivatives+=1
# A bounded support gap and the logarithmic discrete uniqueness sequence.
bl=0
for aa in (math.pi/2,math.pi,2*math.pi):
    for j in (1,2,7,31,1000,1000000):
      h=5+math.log(j+1); u=math.exp(-math.pi*h/(2*aa)); w=math.tanh(math.pi*h/(4*aa))
      assert abs((1-w)-2*u/(1+u))<1e-14 and u>=math.exp(-math.pi*5/(2*aa))/(j+1)-1e-15;bl+=1
# Rounding control: all offsets lie on one translated integer lattice.
rc=0
for n in (5,17,41,97):
    a=rng.uniform(0,n,n); r=np.rint(a); generator=2*np.pi*(a-r)
    assert np.max(np.abs(generator))<=np.pi+1e-12
    assert np.max(np.abs(np.exp(2j*np.pi*r/n)*np.exp(1j*generator/n)-np.exp(2j*np.pi*a/n)))<1e-12
    for s in (0.,.11,.882):
        x=r-s
        assert np.max(np.abs((x[:,None]-x[None,:])-np.rint(x[:,None]-x[None,:])))<1e-12;rc+=1
print(json.dumps(dict(matrix_strip_cases=ct,real_unitary_score_controls=paired,reflected_mixed_CR_controls=derivatives,adjoint_vs_inverse_negative_controls=inverse_counter,strip_disk_identity=bl,isolated_rounding_controls=rc,periodized_poisson=poisson,holomorphic_laplace_bounds=laplace,max_matrix_identity_error=maxerr),sort_keys=True))
