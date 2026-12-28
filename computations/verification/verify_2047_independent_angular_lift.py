"""Independent finite kernels for TRACE-2047, not a proof of the classical gap."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from itertools import combinations, product
from math import atan, pi, sin, cos, tanh
import numpy as np


def rank(a):
    rows=[[F(v) for v in x] for x in a]
    if not rows:return 0
    j=0
    for k in range(len(rows[0])):
        at=next((l for l in range(j,len(rows)) if rows[l][k]),None)
        if at is None:continue
        rows[j],rows[at]=rows[at],rows[j]
        p=rows[j][k]
        rows[j]=[x/p for x in rows[j]]
        for r in range(j+1,len(rows)):
            q=rows[r][k]
            if q:rows[r]=[a-q*b for a,b in zip(rows[r],rows[j])]
        j+=1
        if j==len(rows):break
    return j


def finite_evaluation():
    freqs=[k for k in product(range(-2,3),repeat=2) if k!=(0,0)]
    points=[(0,0),(1,0),(1,1),(2,1),(2,3),(3,3),(0,3)]
    def matrix(z):
        a=[]
        for point in z:
            local=[[],[]]
            for k1,k2 in freqs:
                i=(k1*point[0]+k2*point[1])%4
                c,s=((1,0),(0,1),(-1,0),(0,-1))[i]
                local[0]+=[k2*c,k2*s]
                local[1]+=[-k1*c,-k1*s]
            a+=local
        return a
    yes=collision=0
    for d in range(1,6):
        for z in combinations(points,d):
            assert rank(matrix(z))==2*d
            yes+=1
            if d>=2:
                repeated=z[:-1]+(z[0],)
                assert rank(matrix(repeated))==2*(d-1)
                collision+=1
    return yes,collision


def modes():
    checked=[]
    for bound in range(2,10):
        hit={(1,0),(-1,0),(0,1),(0,-1)}
        while True:
            expanded=set(hit)
            for x,y in product(hit,repeat=2):
                k=(x[0]+y[0],x[1]+y[1])
                if x[0]*y[1]!=x[1]*y[0] and max(abs(k[0]),abs(k[1]))<=bound:
                    expanded.add(k)
            if expanded==hit:break
            hit=expanded
        assert len(hit)==(2*bound+1)**2-1 and (0,0) not in hit
        checked.append(len(hit))
    return checked


def angular():
    t=np.linspace(0,2*pi,400000,endpoint=False)+pi/400000
    x,y=np.cos(t),np.sin(t)
    base=np.mean(abs(y)<abs(x))
    assert abs(base-.5)<1e-5
    results=[]
    for l in (F(5,4),F(3,2),F(2),F(3)):
        # Rational slope strictly between 1 and lambda^2 gives an open wedge
        # of newly captured directions under normalized symplectic stretch.
        slope=(1+l*l)/2
        assert 1<slope<l*l and l*l-slope>0
        observed=np.mean(abs(y)/float(l)<float(l)*abs(x))
        exact=2/pi*atan(float(l*l))
        assert abs(observed-exact)<1e-5 and exact>base
        results.append((str(l),round(exact,7)))
    return results


def symplectic_lift():
    # Smooth exact symplectic composed shears: check divided-difference
    # directions down to a small pair collision, without projecting to a
    # merely coincident scalar point.
    def g(z):
        q,p=z
        Q=q+.17*sin(2*pi*p)
        P=p+.23*cos(2*pi*Q)
        return np.array([Q,P])
    def Dg(z):
        q,p=z
        Q=q+.17*sin(2*pi*p)
        a=.34*pi*cos(2*pi*p)
        b=-.46*pi*sin(2*pi*Q)
        return np.array([[1.,a],[b,1+b*a]])
    rng=np.random.default_rng(550)
    cases=0
    max_error=0.
    for _ in range(50):
        z=rng.uniform(-1,1,size=2)
        u=rng.normal(size=2); u/=np.linalg.norm(u)
        d=Dg(z)
        assert abs(np.linalg.det(d)-1)<1e-12
        v=d@u;v/=np.linalg.norm(v)
        errors=[]
        for r in (1e-3,1e-5,1e-7):
            w=(g(z+r*u)-g(z))/r
            w/=np.linalg.norm(w)
            errors.append(np.linalg.norm(w-v))
        assert errors[-1]<3e-6 and errors[-1]<errors[0]
        max_error=max(max_error,errors[-1]);cases+=1
    return cases,max_error


def word_cancellation():
    rng=np.random.default_rng(71)
    hits=0
    f=np.array([1.,0.],dtype=complex)
    for k,j in product((1,1001,1000000007), repeat=2):
        a=np.diag(np.exp(1j*np.array([k*.8123,k*.031])))
        t=1e-5
        h=np.array([[cos(t),-sin(t)],[sin(t),cos(t)]])
        b=h@np.diag(np.exp(1j*np.array([j*.374,j*.183])))@h.T
        ca,cb=a[0,0],np.exp(1j*j*.374)
        ea=np.linalg.norm(a@f-ca*f)
        eb=np.linalg.norm(b@f-cb*f)
        comm=a@b@a.conj().T@b.conj().T
        assert np.linalg.norm(comm@f-f)<=2*(ea+eb)+1e-12
        assert abs(ca*cb*ca.conjugate()*cb.conjugate()-1)<1e-13
        hits+=1
    # The global integrable-shear countermechanism preserves q-differences.
    for _ in range(20):
        q=rng.random(2);p=rng.random(2);v=rng.random(2)
        forward=np.c_[q,p+np.sin(2*pi*q)]
        shifted=forward+v
        back=np.c_[shifted[:,0],shifted[:,1]-np.sin(2*pi*shifted[:,0])]
        assert abs((back[0,0]-back[1,0])-(q[0]-q[1]))<1e-14
    return hits,20


if __name__=="__main__":
    print("Exact rational distinct configuration evaluations and collision rank drops:",finite_evaluation())
    print("Nonparallel lattice brackets, all nonzero modes:",modes())
    print("Symplectic stretch changes uniform angular measure:",angular())
    print("Smooth pair-direction readout and derivative agreement:",symplectic_lift())
    print("Varying-character commutators and integrable-shear adversaries:",word_cancellation())
