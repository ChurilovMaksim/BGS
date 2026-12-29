#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import json
import numpy as np

def count(points,start,length,N):
    return sum(0 < (t-start)%N <= length for t in points)

def exact_root_controls():
    tests=0
    for N in (5,7,9,13):
        for seed in range(5):
            rng=np.random.default_rng(N*100+seed)
            points=[Q(int(x),4) for x in rng.integers(0,4*N,N)]
            # Every endpoint is on the quarter-grid. E midpoint sums exact.
            origins=[Q(2*i+1,8) for i in range(4*N)]
            for b in range(-N//2,N//2+1):
                root=[count(points,u+b,1,N) for u in points]
                c1=[count(points,x,1,N) for x in origins]
                c3=[count(points,x+b,3,N) for x in origins]
                for power in (1,2,3,4):
                    lhs=Q(sum(r**power for r in root),N)
                    rhs=Q(sum(x*y**power for x,y in zip(c1,c3)),4*N)
                    assert lhs<=rhs
                    tests+=1
                for cut in (0,1,2,3,4):
                    lhs=Q(sum(r for r in root if r>cut),N)
                    rhs=Q(sum(x*y for x,y in zip(c1,c3) if y>cut),4*N)
                    assert lhs<=rhs
                    tests+=1
    return tests

def compactf(x):
    return np.where((x>0.3)&(x<2.8),((x-.3)*(2.8-x))**2,0.)

def compactfp(x):
    return np.where((x>0.3)&(x<2.8),2*(x-.3)*(2.8-x)*(3.1-2*x),0.)

def fixture(N,seed):
    rng=np.random.default_rng(100*N+seed)
    t=np.sort(rng.random(N)*N)
    v=rng.normal(size=N)/3
    d=(t[None,:]-t[:,None])%N
    vi=v[None,:]-v[:,None]
    signed=(-1.)**(((np.arange(N)[None,:]-np.arange(N)[:,None])%N)+1)
    di=np.minimum(d,N-d)
    z=np.sum(1/(1+di)**2,axis=1)
    boundbase=np.sum(np.abs(v)*z)/N
    # Compact test derivative constant of envelope.
    sample=np.linspace(0,3,1001)
    lip=float(np.max(np.abs(compactfp(sample))*(1+sample)**2))
    eps=1e-6
    d2=((t+eps*v)[None,:]-(t+eps*v)[:,None])%N
    e1=0.
    for sign in (np.ones_like(signed),signed):
        q=np.sum(sign*compactf(d))/N
        q2=np.sum(sign*compactf(d2))/N
        deriv=np.sum(sign*compactfp(d)*vi)/N
        e1=max(e1,float(abs((q2-q)/eps-deriv)))
        assert abs(deriv)<=2*lip*boundbase+1e-10
    assert e1<1e-4
    m=np.arange(1,2*N+1)
    w=16*np.maximum(0.,1-4*np.abs(m/N-1.5))**2
    p=np.exp(2j*np.pi*m[:,None]*t[None,:]/N).sum(1)
    dp=(2j*np.pi*m/N)*(np.exp(2j*np.pi*m[:,None]*t[None,:]/N)*v[None,:]).sum(1)
    dv=float(2*np.real(np.sum(w*np.conj(p)*dp))/N**2)
    kprime=(-w*(2*np.pi*m/N))@np.sin(2*np.pi*m[:,None]*d.ravel()[None,:]/N)/N
    kp=kprime.reshape(N,N)
    exact=float(np.sum(kp*vi)/N)
    err=abs(dv-exact)
    assert err<1e-10
    C=float(np.max(np.abs(kp)*(1+di)**2))
    assert abs(exact)<=2*C*boundbase+1e-10
    return e1,err

def main():
    a=exact_root_controls()
    b=[fixture(n,seed) for n in (7,11,17,25) for seed in range(5)]
    print(json.dumps(dict(status='PASS',scope='exact finite root-origin bin/indicator inequalities and finite pair derivative fixtures only; no native moment or asymptotic verification',
      exact_root_origin_controls=a,matrix_free_derivative_cases=len(b),max_finite_difference_error=max(r[0] for r in b),max_canonical_derivative_identity_error=max(r[1] for r in b))))
if __name__=='__main__':main()
