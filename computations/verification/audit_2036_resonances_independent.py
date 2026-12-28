#!/usr/bin/env python3
"""Independent finite rank-one cyclic/dark/multiple-zero and arbitrary
small-rank cofactor, Poisson boundary, DPP scaling and phase-lift tests.
Does not certify ergodicity of the limiting cocycle or native BGS."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from math import factorial
import json
import numpy as np


def blaschke(z, roots, phase):
    z=np.asarray(z,dtype=complex)
    b=phase*z
    for a in roots: b=b*(z-a)/(1-a.conjugate()*z)
    return b


def phase_velocity(z, roots):
    z=np.asarray(z,dtype=complex)
    v=np.ones(z.shape)
    for a in roots: v+=(1-abs(a)**2)/abs(z-a)**2
    return v


def construct(roots,phase,dark):
    # Independent inverse construction: monotone phase lift solves B=1
    # and positive scalar spectral masses are inverse angular slopes.
    degree=len(roots)+1
    theta0=.123
    b0=blaschke(np.exp(1j*theta0),roots,phase)
    start=np.angle(b0)
    def lift(t):
        theta=theta0+t
        z=np.exp(1j*theta)
        # arg(z-a) - arg(z) = arg(1-a/z); no branch crossings.
        return start+degree*t+2*sum(
            np.angle(1-a/z)-np.angle(1-a*np.exp(-1j*theta0)) for a in roots)
    targets=2*np.pi*np.arange(np.ceil(start/(2*np.pi)),np.ceil(start/(2*np.pi))+degree)
    angles=[]
    for target in targets:
        lo,hi=0.,2*np.pi
        for _ in range(53):
            mid=(lo+hi)/2
            if lift(mid)<target:lo=mid
            else:hi=mid
        angles.append(theta0+(lo+hi)/2)
    bright=np.exp(1j*np.array(angles))
    assert np.max(abs(blaschke(bright,roots,phase)-1))<2.e-12
    weights=1/phase_velocity(bright,roots)
    assert abs(weights.sum()-1)<2.e-13
    allroots=np.r_[bright,dark]
    e=np.r_[np.sqrt(weights),np.zeros(len(dark))]
    # Complete a predetermined port to an orthonormal basis; then form
    # the real full exterior compression, not a polynomial recipe for A.
    J=np.linalg.qr(np.column_stack([e,np.eye(len(e))[:,1:]]))[0]
    assert min(np.linalg.norm(J[:,0]+e),np.linalg.norm(J[:,0]-e))<1.e-12
    U=J.conj().T@np.diag(allroots)@J
    return U,weights,bright


def inverse_checks():
    rng=np.random.default_rng(20261228083)
    cases=0;worst=0.;poisson=0.
    for roots in [[],[0,0,0],[.4+.2j,.4+.2j,0,0],[-.2j,.8,.93*np.exp(.3j),0],
                  [.97*np.exp(-.4j),.72j,-.11+.5j]]:
        for j in range(3):
            phase=np.exp(1j*rng.uniform(-np.pi,np.pi))
            dark=np.r_[np.exp(1.7j),np.exp(1.7j),np.exp(-.62j)][:j+1]
            U,w,bright=construct(roots,phase,dark)
            A=U[1:,1:];N=len(U)
            p=np.poly(U);q=np.poly(A)
            expected=np.poly(np.r_[roots,dark])
            assert max(abs(q-expected))<4.e-11
            qstar=q[::-1].conj()
            assert max(abs(p-np.r_[q,0]-p[-1]*np.r_[0,qstar]))<5.e-11
            b=np.exp(1.29j)
            Ub=U.copy();Ub[0]*=b
            assert np.array_equal(Ub[1:,1:],A)
            sample=np.array([.22+.3j,-.5+.17j,.83*np.exp(-1.3j),0,.12j])
            for z in sample:
                g=np.linalg.inv(np.eye(N)-z*U.conj().T)[0,0]
                S=1-1/g
                gb=np.linalg.inv(np.eye(N)-z*Ub.conj().T)[0,0]
                e=max(abs(S-blaschke(z,roots,phase)),abs((1-1/gb)-b.conjugate()*S))
                worst=max(worst,float(e));assert e<2.e-12
            nt=8192;t=np.arange(nt)*(2*np.pi/nt);z=np.exp(1j*t)
            B=blaschke(z,roots,phase)
            deriv=phase_velocity(z,roots)
            assert abs(float(deriv.mean())-(1+len(roots)))<2.e-10
            # The true phase derivative must include zero factors but NOT
            # dark roots. Test in turns/unfolded length, including drift.
            eps=1.e-7
            dtheta=np.angle(blaschke(z*np.exp(1j*eps),roots,phase)/
                            blaschke(z*np.exp(-1j*eps),roots,phase))/(2*eps)
            assert max(abs(dtheta-deriv))<1.e-5
            if 0 in roots:
                without=[a for a in roots if a!=0]
                assert max(abs(deriv-phase_velocity(z,without)-roots.count(0)))<2.e-12
                assert len(roots)+1-roots.count(0)<len(roots)+1
            for z0 in sample:
                P=(1-abs(z0)**2)/abs(z-z0)**2
                err=abs(np.mean(B*P)-blaschke(z0,roots,phase))
                assert err<1.e-12;poisson=max(poisson,float(err))
            if roots:
                assert np.max(abs(blaschke(bright,roots,phase*b)-1))>.5
            cases+=1
    return cases,worst,poisson


def multiport():
    rng=np.random.default_rng(72636)
    maxerr=0.;cases=0
    for N in (5,8,11):
        for d in range(1,4):
            for _ in range(4):
                W=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
                U=np.linalg.qr(W)[0]
                A=U[d:,d:]
                for z in [.41-.3j,-.7+.05j,.71j,0]:
                    G=np.linalg.inv(np.eye(N)-z*U.conj().T)[:d,:d]
                    S=np.eye(d)-np.linalg.inv(G)
                    p=np.linalg.det(z*np.eye(N)-U)
                    q=np.linalg.det(z*np.eye(N-d)-A)
                    err=abs(np.linalg.det(S)-(-z)**d*q/(p*np.linalg.det(G)))
                    assert err<5.e-13;maxerr=max(maxerr,float(err));cases+=1
    return cases,maxerr


def kernel(N,d,x,y,u,v):
    # Exact disk area kernel times Jacobian geometric mean.
    j=np.arange(N-d,dtype=float)
    coeff=np.ones(N-d)
    for l in range(1,d+1):coeff*=j+l
    out=np.dot(coeff,np.exp(j*(-y-v+2j*np.pi*(x-u))/N))/factorial(d-1)
    w=(np.expm1(-2*y/N)*np.expm1(-2*v/N))**((d-1)/2)
    return (2/N**2)*np.exp(-(y+v)/N)*w*out


def target(d,x,y,u,v):
    ts,w=np.polynomial.legendre.leggauss(80)
    ts=(ts+1)/2;w/=2
    pre=2**d*(y*v)**((d-1)/2)/factorial(d-1)
    return pre*np.dot(w,ts**d*np.exp(ts*(-y-v+2j*np.pi*(x-u))))


def density_scaling():
    rng=np.random.default_rng(1936)
    points=rng.uniform(-1.4,1.4,size=(30,4))
    points[:,[1,3]]=np.abs(points[:,[1,3]])+.02
    errors={}
    for d in (1,2,4):
        e=[]
        values=[target(d,*p) for p in points]
        for N in (64,256,1024):
            e.append(max(abs(kernel(N,d,*p)-v) for p,v in zip(points,values)))
        assert e[-1]<e[0]/12 and e[-1]<.005
        errors[str(d)]=[float(x) for x in e]
    ts,w=np.polynomial.legendre.leggauss(100)
    ts=(ts+1)/2;w/=2
    def tail(d,y):
        t=2*ts*y
        return float(w@ (np.exp(-t)*sum(t**j/factorial(j) for j in range(d))))
    for d in (1,2,4):
        assert abs(tail(d,0)-1)<1.e-15
        vals=[tail(d,y) for y in [.002,.2,2,20,1000]]
        assert all(a>b for a,b in zip(vals,vals[1:]))
        assert 1-vals[0]<.006 and vals[-1]<.003
        # Both endpoints carry negligible normalized mass in the
        # integrated limiting profile; broad tail is ~d/(2y).
        assert abs(vals[-1]*1000-d/2)<.002
    # Distinct resonance angles and nonzero widths: finite Poisson
    # derivative term converges to the line kernel with exact 2pi factor.
    for y in (.07,.9,7):
        x=np.linspace(-2,2,41)
        line=2*y/(y*y+4*np.pi*np.pi*x*x)
        n=16384
        r=np.exp(-y/n)
        cir=((1-r*r)/n)/abs(1-r*np.exp(2j*np.pi*x/n))**2
        assert max(abs(cir-line))<1.e-6
    return errors


def lift_negative():
    # A finite cyclic base is ergodic, but a coboundary cocycle admits
    # stationary graph lifts at every initial orientation. Its product
    # lift is NOT ergodic. This rejects the tempting base-only argument.
    p=17
    g=np.exp(2j*np.pi*np.arange(p)**2/p)
    a=np.roll(g,-1)/g
    for c in [1,1j,-1]:
        b=c*g
        assert max(abs(b*a-np.roll(b,-1)))<1.e-14
        assert max(abs(np.conj(b)*g-np.conj(c)))<1.e-14
    return p


if __name__=='__main__':
    c,e,r=inverse_checks();m,ec=multiport()
    print(json.dumps({'rank_one_dark_and_zero_cases':c,'identity_error':e,'poisson_error':r,
        'multiport_cases':m,'multiport_cofactor_error':ec,
        'weak_kernel_scaling_max_errors':density_scaling(),
        'base_ergodicity_counterexample_cycle':lift_negative()},sort_keys=True))
