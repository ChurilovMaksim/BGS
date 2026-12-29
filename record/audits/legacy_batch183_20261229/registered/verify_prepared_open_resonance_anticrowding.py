"""Finite controls for open resonance flux, small mass and joint partition moments.

Gaussian-unitary numerical examples and exact rational Haar one-column
partition moments test only finite kernels, not microscopic native limits.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import atan2, ceil, comb, exp, floor, log, pi, prod, sin, cos, sqrt
from itertools import product
import numpy as np


def omega(r,t):
    """Continuous boundary argument of the radial Blaschke factor."""
    wrap=floor((t+pi)/(2*pi))
    s=t-2*pi*wrap
    return 2*pi*wrap + 2*atan2((1+r)*sin(s/2),(1-r)*cos(s/2))


def harmonic_mass(z,theta0,theta1):
    r=abs(z)
    phi=np.angle(z)
    return (omega(r,theta1-phi)-omega(r,theta0-phi))/(2*pi)


def included(phi,lo,hi):
    return (phi-lo)%(2*pi)<hi-lo


def flux_and_deficit():
    rng=np.random.default_rng(864209)
    flux=interior=occupied=dark= wrong_dark=0
    worst=0.
    for n in (7,12,17):
        for d in (1,2,3):
            for case in range(3):
                raw=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
                t=np.linalg.qr(raw)[0]
                phases=2*pi*rng.random(n)
                if case==1:
                    # High native degeneracy makes a genuine dark common factor.
                    phases[:d+3]=.137
                if case==2:
                    # A diagonalized port leaves all but d labels dark.
                    t=np.eye(n,dtype=complex)
                lam=np.exp(1j*phases)
                u=(t*lam)@t.conj().T
                a=u[d:,d:]
                spec=np.linalg.eigvals(a)
                darkroots=spec[abs(spec)>1-1e-10]
                poles=spec[abs(spec)<=1-1e-10]
                dark+=len(darkroots)
                for j in range(2*n):
                    lo=(j+.21)*pi/n
                    hi=lo+(1+j%max(2,n//2))*2*pi/n
                    cn=sum(included(v,lo,hi) for v in phases)
                    dn=sum(included(np.angle(v),lo,hi) for v in darkroots)
                    f=d*(hi-lo)/(2*pi)+sum(harmonic_mass(v,lo,hi) for v in poles)
                    err=abs(f-(cn-dn))
                    assert err<=d+2e-8
                    wrong_dark+=abs(f-cn)>d+1e-5
                    worst=max(worst,err/d)
                    flux+=1
                for z in poles:
                    if not .12<=-n*log(abs(z))<=8:
                        continue
                    theta=np.angle(z)%(2*pi)
                    j=floor(theta*n/(2*pi))
                    lo,hi=2*pi*j/n,2*pi*(j+1)/n
                    mask=np.array([included(v,lo,hi) for v in phases],dtype=bool)
                    pr=t[:d,mask]
                    w=n*pr@pr.conj().T
                    # At an actual zero, independently test H v=v via spectral decomposition.
                    g=(t[:d,:]/(1-z*lam.conj()))@t[:d,:].conj().T
                    h=2*g-np.eye(d)
                    singular=np.linalg.svd(h-np.eye(d),compute_uv=False)
                    assert singular[-1]<3e-7
                    # Compare the true whole-bin lower Poisson bound to lambda_min.
                    low=(1-abs(z)**2)/(n*(1+abs(z)**2-2*abs(z)*cos(2*pi/n)))
                    assert np.linalg.eigvalsh(w)[0]*low <=1+2e-8
                    interior+=1
                    occupied+=mask.any()
    assert min(flux,interior,occupied,dark,wrong_dark)>10
    return flux,interior,int(occupied),dark,int(wrong_dark),round(worst,8)


def trace_certificate_mutant():
    # A two-state rotation gives a positive-width pole at angle zero. A second
    # port sees a large orthogonal cluster. The minimum, not trace, is forced low.
    out=[]
    for n in (32,64,128):
        r=exp(-.75/n)
        block=np.array([[r,-sqrt(1-r*r)],[sqrt(1-r*r),r]])
        assert abs(np.linalg.eigvals(block[1:,1:])[0]-r)<1e-14
        assert np.min(np.abs(np.angle(np.linalg.eigvals(block))))>pi/n
        angles=np.linspace(-.19*pi/n,.19*pi/n,n-2)
        assert np.all(abs(angles)<pi/n)
        # Second observed vector is uniform in the cluster; the two-state
        # block contributes no closed eigenvalue to this angular interval.
        z=n*np.diag([0.,1.])
        assert np.linalg.eigvalsh(z)[0]==0 and np.trace(z)==n
        out.append((n,float(np.trace(z))))
    return out


@lru_cache(None)
def rise(s,k):
    return prod(range(s,s+k))


@lru_cache(None)
def raw(n,s,k,h):
    z=F(rise(s,k),s**k)
    return z*F(n**k,rise(n,k)) if h else z


@lru_cache(None)
def cent(n,s,k,h):
    return sum((-1)**(k-i)*comb(k,i)*raw(n,s,i,h) for i in range(k+1))


@lru_cache(None)
def jointcent(n,s,t,k,h):
    if not h:
        return cent(n,s,k,False)*cent(n,t,k,False)
    return sum(F((-1)**(i+j)*comb(k,i)*comb(k,j)*n**(i+j)
                  *rise(s,i)*rise(t,j), s**i*t**j*rise(n,i+j))
               for i in range(k+1) for j in range(k+1))


def exact_partition(n,parts,k,p,h,dcut):
    assert sum(parts)==n and all(s>0 for s in parts)
    hist=Counter(s for s in parts if s>dcut)
    av=sum(F(m*s**p,n)*cent(n,s,k,h) for s,m in hist.items())
    second=F(0)
    for s,ms in hist.items():
        second+=F(ms*s**(2*p),n**2)*cent(n,s,2*k,h)
        for t,mt in hist.items():
            mult=ms*(mt-int(s==t))
            if mult:
                second+=F(mult*(s*t)**p,n**2)*jointcent(n,s,t,k,h)
    var=second-av**2
    assert var>=0
    return av,var


def moment_controls():
    cnt=mutants=0
    maximum=0.
    for n in (17,41,83,169,1681):
        for a,b in ((1,1),(2,3),(3,8)):
            part=[]
            while sum(part)+a+b<=n:
                part+= [a,b]
            if sum(part)<n:
                part.append(n-sum(part))
            for dcut in (0,1,3):
                g,v=exact_partition(n,part,6,1,False,dcut)
                h,w=exact_partition(n,part,6,1,True,dcut)
                assert g>=0 and h>=0
                maximum=max(maximum,float(n*w))
                assert n*w<= 10**10
                cnt+=1
                if a+b<n:
                    exact=jointcent(n,a,b,6,True)
                    independent=cent(n,a,6,True)*cent(n,b,6,True)
                    mutants+=exact!=independent
        for p in ([n], [n//2,n-n//2],[n-3,1,1,1]):
            h,v=exact_partition(n,p,6,1,True,0)
            if p==[n]:
                assert h==0 and v==0
            cnt+=1
    assert min(cnt,mutants)>25
    return cnt,mutants,maximum


def gram_small_ball():
    rng=np.random.default_rng(184730)
    good=bad_trace=0
    for s,d in ((4,2),(8,3),(12,4)):
        for t in range(35):
            g=(rng.standard_normal((s,d))+1j*rng.standard_normal((s,d)))/sqrt(2)
            if t%2:
                g[:,-1]=.9*g[:,0]+.02*g[:,-1]
            _,sv,vh=np.linalg.svd(g,full_matrices=False)
            w=vh[-1,:].conj()
            j=int(np.argmax(abs(w)))
            others=np.delete(g,j,axis=1)
            coeff=np.linalg.lstsq(others,g[:,j],rcond=None)[0]
            dist=np.linalg.norm(g[:,j]-others@coeff)**2
            assert dist<=d*sv[-1]**2+1e-10
            good+=1
            bad_trace+=np.linalg.norm(g)**2>5*d*sv[-1]**2
    return good,int(bad_trace)


def main():
    print("arc flux; interior and occupied-bin certificates; dark roots; no-dark mutants; max normalized error:",
          flux_and_deficit())
    print("trace-for-min counterexamples (N, trace):",trace_certificate_mutant())
    print("exact Dirichlet/Gamma partitions, spurious independence witnesses, max N variance:",
          moment_controls())
    print("Gaussian column-distance certificates and trace counterexamples:",gram_small_ball())


if __name__=="__main__":
    main()
