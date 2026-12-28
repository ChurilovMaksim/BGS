if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

"""Finite hostile projection/small-ball and exact-origin gradient controls."""
from fractions import Fraction as F
from itertools import product
from math import prod
import numpy as np
from scipy.special import j0
from scipy.integrate import quad

rng=np.random.default_rng(1903)

def characteristic_controls():
    # Normalized Gaussian product is bounded uniformly in every possible
    # positive weight allocation, even one weight carrying all variance.
    for weights in [[F(1)],[F(1,2),F(1,2)],
        [F(1,97)]+[F(1,97)]*96,[F(2,3),F(1,9),F(2,9)]]:
        assert sum(weights)==1
        for t in map(F,['0','.1','1','2','7.25','83']):
            assert prod(1+t*t*w for w in weights)>=1+t*t
    # Non-diagonal rank-one projection in dimension two:
    # phase contrast has Bessel-squared characteristic.
    v=np.ones(2)/np.sqrt(2)
    H=np.outer(v,v)
    for t in [0.,.03,.22,1.,2.,4.,14.]:
        n=4096
        phase=2*np.pi*np.arange(n)/n
        q=1+np.cos(phase)
        got=abs(np.mean(np.exp(1j*t*q)))**2
        assert abs(got-j0(t)**2)<1e-12
        if t:
            ref=1/(1+t*t)
            caps=(H.diagonal()**2).sum()
            assert abs(got-ref)<=10*(t*t+t**4)*caps
    # Correctly excluded diagonal nonzero projection: contrast identically
    # zero despite positive count, showing native flatness is essential.
    for phase in [0.,.9,5.]:
        x=np.array([1.,np.exp(1j*phase)])
        assert np.vdot(x,np.diag([1.,0.])@x)==1
    print("Exact rational Gaussian product bound, rank-one Bessel characteristic,"
          " and non-delocalized projection countercontrol passed.")


def exact_origin_pieces(N,x,windows):
    ends={0.,float(N)}
    for l,r in windows:
        for xx in x:
            ends.add(float((xx-l)%N));ends.add(float((xx-r)%N))
    ends=sorted(ends)
    T=np.array([(a+b)/2 for a,b in zip(ends,ends[1:])])
    wt=np.diff(ends)/N
    labels=[]
    for l,r in windows:
        assert r-l<N
        mask=(np.floor((T[:,None]+r-x)/N)-np.floor((T[:,None]+l-x)/N))
        labels.append(mask)
    return wt,labels


def psi(s):
    # C1 smooth enough for gradient fixture; C-infinity in analytic theorem.
    a=np.abs(s);u=np.clip(a-1,0,1)
    return 1-3*u*u+2*u*u*u

def dpsi(s):
    a=np.abs(s);u=np.clip(a-1,0,1)
    return (-6*u+6*u*u)*np.sign(s)


def exact_origin_gradient():
    N=7;x=np.array([.03,.07,.07,2.4,3.8,5.9,6.97])
    windows=[(-.3,.4),(.1,1.31),(2.65,4.14)]
    wt,labels=exact_origin_pieces(N,x,windows)
    qr,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))
    H=np.array([np.einsum('ij,tj,kj->tik',qr,b,qr.conj()) for b in labels])
    bsum=sum(r-l for l,r in windows)
    for H_j,(l,r) in zip(H,windows):
        assert np.max(abs(np.einsum('t,tij->ij',wt,H_j)-np.eye(N)*(r-l)/N))<1e-13
    empty=np.all(np.array(labels).sum(axis=2)==0,axis=0)
    void=wt[empty].sum()
    epsilon=.2
    z=np.exp(2j*np.pi*rng.random(N));w=np.exp(2j*np.pi*rng.random(N))
    def C(zz,ww):
        q=(np.einsum('i,dtij,j->dt',zz.conj(),H,zz)-
           np.einsum('i,dtij,j->dt',ww.conj(),H,ww)).real
        return float(wt@psi(q/epsilon).prod(axis=0))
    assert C(z,w)>=void-1e-13
    s=(np.einsum('i,dtij,j->dt',z.conj(),H,z)-
       np.einsum('i,dtij,j->dt',w.conj(),H,w)).real/epsilon
    A=[]
    for j in range(len(windows)):
        deriv=dpsi(s[j])/epsilon*psi(np.delete(s,j,axis=0)).prod(axis=0)
        A.append(np.einsum('t,t,tij->ij',wt,deriv,H[j]))
    A_sum=sum(A)
    dz=2*np.imag(z.conj()*(A_sum@z))
    dw=-2*np.imag(w.conj()*(A_sum@w))
    assert (dz**2).sum()+(dw**2).sum()<=8*(1.5*bsum/epsilon)**2/N+1e-12
    for j in range(N):
        step=np.zeros(N);step[j]=1e-6
        nz=(C(z*np.exp(1j*step),w)-C(z*np.exp(-1j*step),w))/(2e-6)
        nw=(C(z,w*np.exp(1j*step))-C(z,w*np.exp(-1j*step)))/(2e-6)
        assert abs(nz-dz[j])+abs(nw-dw[j])<2e-8
    print("Exact common-origin piecewise projection averages, overlap-clipped void,"
          " and signed two-preparation gradient cap passed.")


def gaussian_smoothing_control():
    # Elementary integral orders used in the proof; no external smoothing lemma.
    for b in [.05,.4,1.]:
        for power in [0,2,4]:
            val=quad(lambda u: (u/b)**power*np.exp(-u*u/2),-12,12)[0]/np.sqrt(2*np.pi)
            target={0:1,2:1,4:3}[power]*b**(-power)
            assert abs(val-target)<=1e-11*target
    # If b>=L^-1/5 then b^-4 / L <= b. Check exponent exactly.
    assert 4*F(1,5)+F(1,5)==1
    print("Gaussian smoothing integral scaling and exact small-ball balancing exponent passed.")


if __name__=='__main__':
    characteristic_controls();exact_origin_gradient();gaussian_smoothing_control()
    print("No literal native void probability or unweighted Sine₂ limit was numerically evaluated.")
