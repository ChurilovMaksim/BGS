"""Independent controls for scaled AW, dyadic capture and pairing insertion."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product
from math import log, pi
import numpy as np


def window(R):
    m=int(np.ceil(np.sqrt(R)))
    points=np.array(list(product(range(-m,m+1),repeat=2)))
    v=np.maximum(0,1-np.sum(points**2,axis=1)/R)**2
    v/=np.linalg.norm(v)
    return points,v


def hval(x,R,norm):
    return np.maximum(0,1-np.sum(np.array(x)**2,axis=-1)/R)**2/norm


def bump(eta):
    r=np.linalg.norm(eta,axis=-1)
    return np.maximum(0,1-((r-1.1)/.6)**2)**2

COEFF={(0,0):1+0j,(1,0):.1+0j,(-1,0):.1+0j,(0,1):-.05j,(0,-1):.05j}


def wrap(x,n):
    return (np.asarray(x)+n//2)%n-n//2


def scaled_aw():
    reports=[]
    rng=np.random.default_rng(941)
    for R in (16,64,256,1024):
        n=16*R+1
        pts,amp=window(R)
        norm=np.linalg.norm(np.maximum(0,1-np.sum(pts**2,axis=-1)/R)**2)
        worst=0.
        for w in [*rng.integers(-2*R,2*R+1,size=(45,2)),(n//2,0),(-n//2,1)]:
            w=np.asarray(w)
            w0=wrap(w-pts,n)
            for l,c in COEFF.items():
                target=wrap(w+l,n)
                d=tuple(target-w)
                cb=COEFF.get(d,0.)
                aw=cb*np.sum(amp*hval(wrap(target-w0,n),R,norm)*bump(w0/R))
                # B short l uses coefficient c even when its index wraps.
                q=c*bump(w/R)
                if d!=l:assert q==0 and aw==0
                worst=max(worst,abs(aw-q))
        assert worst<=3/np.sqrt(R)
        reports.append(worst)
    assert reports[-1]<reports[0]
    return reports


def dyadic():
    # Smooth-ish partition of unity normalizing a bump over all dyadic
    # dilates. Check its slow weighted envelope, even through seams.
    u=np.linspace(-7,60,15000)
    js=np.arange(-80,120)
    x=np.exp(np.clip(u[:,None]-js[None,:]*log(2),-100,100))
    h=np.maximum(0,1-((x-1.19)/.6)**2)**3
    h/=h.sum(axis=1)[:,None]
    assert max(abs(h.sum(axis=1)-1))<2e-15
    results=[]
    for K in (4,8,16):
        lo,hi=5,50
        weights=np.minimum(1,np.maximum(0,np.minimum((js-(lo-K))/K,((hi+K)-js)/K)))
        a=h@weights
        # Compare with envelope shifted by log of a fixed change of chord radius.
        shift=log(3.2)
        xl=np.exp(np.clip((u+shift)[:,None]-js[None,:]*log(2),-100,100))
        hl=np.maximum(0,1-((xl-1.19)/.6)**2)**3
        hl/=hl.sum(axis=1)[:,None]
        e=max(abs(hl@weights-a))
        assert e<=4/K and np.max(a)<=1+1e-14 and min(a)>=-1e-14
        results.append(e)
    assert results[-1]<results[1]<results[0]
    return results


def insertion():
    rng=np.random.default_rng(771)
    n=3
    # Coordinates ordered (+1,+2,-1,-2); insert identity in (+1,-2).
    J=np.zeros((n**4,n**2),dtype=complex)
    for p,m,i in product(range(n),repeat=3):
        J[np.ravel_multi_index((i,p,m,i),(n,)*4),p*n+m]=1/np.sqrt(n)
    assert np.max(abs(J.conj().T@J-np.eye(n*n)))<1e-14
    id0=np.eye(n).ravel()/np.sqrt(n)
    p1=np.zeros(n**4,dtype=complex)
    for i,j in product(range(n),repeat=2):
        p1[np.ravel_multi_index((i,j,i,j),(n,)*4)]=1/n
    p2=J@id0
    span=np.array([p1,p2]).T
    pro=span@np.linalg.inv(span.conj().T@span)@span.conj().T
    q=rng.normal(size=n**4)+1j*rng.normal(size=n**4)
    q-=pro@q
    assert abs(np.vdot(id0,J.conj().T@q))<1e-13
    cases=0
    for _ in range(5):
        v=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        u1=np.kron(v,v.conj())
        u2=np.kron(np.kron(v,v),np.kron(v.conj(),v.conj()))
        P=J@J.conj().T
        assert np.max(abs(u2@J-J@u1))<1e-13
        assert np.max(abs(u2@P-P@u2))<1e-13
        cases+=1
    # True balanced finite Weyl character: use all torsion translations,
    # verify exact finite group average commutes with the paired insertion.
    for a,b in product(range(n),repeat=2):
        s=np.roll(np.eye(n),a,axis=0)@np.diag(np.exp(2j*pi*b*np.arange(n)/n))
        t1=np.kron(s,s.conj())
        t2=np.kron(np.kron(s,s),np.kron(s.conj(),s.conj()))
        assert np.max(abs(t2@J-J@t1))<1e-13
        cases+=1
    return cases


if __name__=="__main__":
    print("Sublinear positive-window shift/alias controls, max bound:",scaled_aw())
    print("Dyadic weights through both log cutoffs:",dyadic())
    print("Crossed pairing isometry and all finite translations:",insertion())
