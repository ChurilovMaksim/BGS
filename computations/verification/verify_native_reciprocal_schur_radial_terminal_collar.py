#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import random
import mpmath as mp
mp.mp.dps = 90

def poly(zs):
    c = [mp.mpc(1)]
    for z in zs:
        c = [c[0]] + [c[i] - z*c[i-1] for i in range(1,len(c))] + [-z*c[-1]]
    return c

def eliminate(q):
    b = q[-1]
    d = 1-abs(b)**2
    assert d > 0
    return b, [(q[j]-b*mp.conj(q[-1-j]))/d for j in range(len(q)-1)]

def exact_test(zs,a):
    n=len(zs); r=mp.exp(-a/(2*n)); x=r*r
    c=poly(zs)
    q=[c[j]*r**j for j in range(n+1)]
    b,q=eliminate(q)
    assert abs(b-c[-1]*r**n)<mp.mpf('1e-80')
    for j in range(n):
        assert abs(q[j]-c[j]*r**j*(1-r**(2*(n-j)))/(1-r**(2*n)))<mp.mpf('1e-75')
    logs=[-mp.log1p(-abs(b)**2)]
    while len(q)>1:
        b,q=eliminate(q)
        logs.append(-mp.log1p(-abs(b)**2))
    E=sum((n-i)*v for i,v in enumerate(logs))
    pair=-sum(mp.log(abs(1-x*z*mp.conj(w))) for z in zs for w in zs)
    assert abs(E-pair)<mp.mpf('1e-50')
    # Direct partial fractions for the unnormalised reciprocal Hardy norm.
    A=[1/mp.fprod(1-w/z for j,w in enumerate(zs) if i!=j) for i,z in enumerate(zs)]
    H=sum(A[i]*mp.conj(A[j])/(1-x*z*mp.conj(w))
          for i,z in enumerate(zs) for j,w in enumerate(zs))
    assert abs(mp.exp(sum(logs))/H-1)<mp.mpf('1e-50')
    assert abs(E/n +mp.log1p(-x**n) -sum((n-i)*v/n for i,v in enumerate(logs) if i))<mp.mpf('1e-60')

def asymptotic_test(n,a):
    # Polynomial with a macroscopic clock and three fixed extra points.
    # This is only a scale-control spectrum, not a native simulation.
    extra=[mp.exp(1j*mp.mpf(t)) for t in ('.123','1.437','2.721')]
    c0=poly(extra)
    c=[mp.mpc(0)]*(n+1)
    for j,v in enumerate(c0):
        c[j]+=v; c[n-3+j]-=v
    r=mp.exp(-a/(2*n))
    q=[c[j]*r**j for j in range(n+1)]
    _,q=eliminate(q)
    eta=c[-1]*a*mp.exp(-a/2)/(1-mp.exp(-a))
    errs=[]
    for i in range(1,9):
        b,q=eliminate(q)
        p=sum(z**i for z in extra)
        err=abs(n*b+eta*mp.conj(p))
        errs.append(float(n*err))
    assert max(errs)<12
    return max(errs)

def main():
    rng=random.Random(9212026)
    count=0
    for n in range(2,15):
        for trial in range(7):
            a=mp.mpf(str(.25+trial*.55))
            # distinct random nodes including close pairs
            angles=sorted(mp.mpf(str(rng.random()))*2*mp.pi for _ in range(n))
            if trial==0: angles[1]=angles[0]+mp.mpf('1e-7')
            exact_test([mp.exp(1j*t) for t in angles],a)
            count+=1
    worst=0
    for a in map(mp.mpf,('.3','1','4')):
        for n in (41,101,401,1681):
            worst=max(worst,asymptotic_test(n,a))
    print(f'PASS {count} direct complex Schur/Toeplitz/Hardy controls, 96 fixed-depth controls; max N*scaled residual {worst:.6g}')
if __name__=='__main__':
    main()
