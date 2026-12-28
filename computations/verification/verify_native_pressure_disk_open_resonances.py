"""Finite exact moments, analytic disk kernels and actual pole obstructions.

No finite computation proves the asserted native limiting random analytic law.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from itertools import product
from math import ceil, comb, log, pi
import numpy as np


def gaussian_fourth():
    # Finite radial law matching standard complex Gaussian all degree <= 4.
    # Draw independently from these 8 equiprobable labels, then multiply by sqrt2.
    # The outer product is Gaussian integer exactly, no sqrt2 representation needed.
    roots=[0j]*4 + [1+0j,1j,-1+0j,-1j]
    checked=wrong=0
    d=3
    for a,b,c,e in product(range(d),repeat=4):
        covariance=pseudo=0j
        for g in product(roots,repeat=d):
            x=2*g[a].conjugate()*g[b]-(a==b)
            y=2*g[c].conjugate()*g[e]-(c==e)
            covariance+=x*y.conjugate()
            pseudo+=x*y
        assert covariance==len(roots)**d*(a==c)*(b==e)
        assert pseudo==len(roots)**d*(a==e)*(b==c)
        wrong+=covariance!=pseudo
        checked+=2
    assert wrong>0
    return checked,wrong


def raw_centered_exact():
    # Deterministic phase arrays. Verify the centered scalar frequency
    # covariances by direct summation over the exact rational weights.
    hits=adversaries=0
    for phases in ((1,1j,-1,-1j),(1,1,1j,-1),(1,1j,1j,1j,-1)):
        n=len(phases)
        for m,k in product(range(1,6),repeat=2):
            a=[complex(z)**(-m) for z in phases]
            b=[complex(z)**(-k) for z in phases]
            sa,sb=sum(a),sum(b)
            c=sum((n*x-sa)*(n*y-sb).conjugate() for x,y in zip(a,b))
            p=sum((n*x-sa)*(n*y-sb) for x,y in zip(a,b))
            assert c==n**2*sum(complex(z)**(k-m) for z in phases)-n*sa*sb.conjugate()
            assert p==n**2*sum(complex(z)**(-k-m) for z in phases)-n*sa*sb
            adversaries+=c==p
            hits+=2
    assert adversaries<hits//2
    return hits,adversaries


def pressure_radius():
    # Exact rational analogue P=log4, R_P=1/2. q is the first power of 4
    # at or above N. Verify growth/decay of the actual coherent main term
    # squared on the witness radii, even far along the 41-tower.
    lower,upper=[],[]
    cases=0
    for k in range(2,15):
        n=41**k
        q=0
        while 4**q<n:
            q+=1
        L,s=divmod(n,q)
        assert 4**(q-1)<n<=4**q
        assert L*q+s==n and 0<=s<q
        for r,seq in ((F(1,3),lower),(F(2,3),upper)):
            lo=F((L*q)**2,n)*r**(2*(q-1))/(1+r**q)**2
            hi=F((L*q)**2,n)*r**(2*(q-1))/(1-r**q)**2
            assert 0<lo<=hi
            seq.append(lo)
            cases+=1
        for m in range(1,2*q+1):
            t=L*q*int(m%q==0)+ (s if s and m%s==0 else 0)
            assert t<=4**m
    assert lower[-1]<lower[0]/1000
    assert upper[-1]>1000*upper[0]
    return cases,float(lower[-1]),float(upper[-1])


def compression_checks():
    rng=np.random.default_rng(76349)
    hits=orientation_errors=0
    for n in (5,8,14):
        phases=np.exp(2j*pi*np.arange(n)/n)
        for d in (1,2,3):
            for variant in (0,1):
                u=np.linalg.qr(rng.standard_normal((n,n))+1j*rng.standard_normal((n,n)))[0]
                if variant: phases[1]=phases[0]
                full=(u*phases)@u.conj().T
                a=full[d:,d:]
                for z in (0j,.18+.21j,.4-.09j):
                    norm=-np.sqrt(n)*(u[:d,:]/(z-phases))@u[:d,:].conj().T
                    observed=np.linalg.det(norm)
                    actual=(-1)**d*n**(d/2)*np.linalg.det(z*np.eye(n-d)-a)/np.linalg.det(z*np.eye(n)-full)
                    assert abs(observed-actual)<1e-8*(1+abs(actual))
                    wrong=(-1)**d*n**(d/2)*np.linalg.det(z*np.eye(n-d)-a.conj())/np.linalg.det(z*np.eye(n)-full.conj())
                    orientation_errors+=abs(observed-wrong)>1e-6
                    hits+=1
    assert orientation_errors>20
    return hits,orientation_errors


def disk_kernel():
    max_error=0.
    for d in range(1,5):
        for z,w in ((.1+.2j,.25-.02j),(-.6,.18j),(.55+.3j,.32-.4j),(.7,.7)):
            x=z*complex(w).conjugate()
            actual=sum(comb(j+d,d)*x**j for j in range(160))
            target=(1-x)**(-d-1)
            err=abs(actual-target)
            assert err<1e-11
            max_error=max(max_error,err)
        for r in (.2,.5,.75):
            # Approximate radial integral of the diagonal reference intensity.
            grid=(np.arange(10000)+.5)*r/10000
            integrated=np.sum(2*d*grid/(1-grid*grid)**2)*r/10000
            assert abs(integrated-d*r*r/(1-r*r))<1e-7
    return 16,12,max_error


def winding(z):
    return int(round(np.angle(np.roll(z,-1)/z).sum()/(2*pi)))


def clustered_true_poles():
    rng=np.random.default_rng(779)
    counts=[]
    # Use exact repeated array, independent exponential weights. Uniform
    # simple splitting has analytic per-label perturbation bound shown below.
    for n in (41,41**2,41**3,41**4):
        q=ceil(log(n)/log(4))
        L,s=divmod(n,q)
        ang=np.exp(2j*pi*np.arange(q)/q)
        if s:
            ang=np.r_[ang,np.exp(2j*pi*np.arange(s)/s)]
        shape=[L]*q+[1]*s
        r=.86
        t=r*np.exp(2j*pi*np.arange(2048)/2048)
        bad=valid=exact=0
        for _ in range(20):
            weights=rng.gamma(shape,1.)
            weights/=weights.sum()
            f=np.sum(weights[None,:]/(ang[None,:]-t[:,None]),axis=1)
            # Strict sample-to-entire-circle margin using derivative bound
            # sum w/|lambda-z|^2 <= (1-r)^(-2).
            margin=np.min(abs(f))-r*pi/2048/(1-r)**2
            # For the simple splitting perturbation <= N^-4, uniform
            # difference of this rational field is <= N^-4/(1-r)^2.
            if margin>n**-4/(1-r)**2:
                valid+=1
                exact+= winding(f)==q-1
            if n==41:
                # A fully independent true matrix compression with every
                # label simple, weights distributed within each group.
                original=np.repeat(ang,shape)
                pert=np.arange(n)*n**-5
                simple=original*np.exp(1j*pert)
                raw=np.concatenate([np.full(h,a/h) for h,a in zip(shape,weights)])
                v=np.sqrt(raw)
                v[0]-=1
                h=np.eye(n)-2*np.outer(v,v)/np.dot(v,v)
                a=(h@np.diag(simple)@h)[1:,1:]
                c=(abs(np.linalg.eigvals(a))<r).sum()
                fs=np.sum(raw[None,:]/(simple[None,:]-t[:,None]),axis=1)
                if margin>n**-4/(1-r)**2:
                    assert c==winding(fs)==winding(f)
                    bad+=c!=q-1
        counts.append((n,q,valid,exact,bad))
    assert counts[-1][2]==counts[-1][3]==20
    return counts


def main():
    print("exact centered fourth moments and index-order mutants:",gaussian_fourth())
    print("exact clock covariances and pseudo-covariance controls:",raw_centered_exact())
    print("rational critical radius controls (cases, below, above):", pressure_radius())
    print("cofactors of true complex compressions and wrong orientation witnesses:",compression_checks())
    print("weighted Bergman kernel and radial integrals:",disk_kernel())
    print("clustered true compression counts (N,q,certified, q-1, exceptions small N):",
          clustered_true_poles())


if __name__=="__main__":
    main()
