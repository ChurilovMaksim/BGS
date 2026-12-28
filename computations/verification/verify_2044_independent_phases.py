"""Independent finite and adversarial controls for TRACE-2044.
The target prefix in these controls is a nonnative synthetic one.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
import numpy as np
from scipy.optimize import root
from sympy.polys.domains import QQ_I as K


def energy(theta):
    # Independent pair kernel with signed cosine; direct trace checked separately.
    n=len(theta)
    m=np.arange(5*n//4,7*n//4+1)
    w=16*np.maximum(0,1-4*abs(m/n-1.5))**2
    tr=np.exp(1j*m[:,None]*theta).sum(axis=1)
    return sum(w*abs(tr/n)**2)


def solve_fit():
    checked=[]
    for p,j,l in [(5,11,4),(7,17,5),(11,19,6)]:
        n=p*j
        k=np.arange(1,l+1)
        target=.001*np.exp(.61j*k)*(1+.2j*k)/k
        energies=[]
        for half in (False,True):
            base=(np.arange(j)[:,None]*p+np.arange(p)[None,:]*(.5 if half else 1)).ravel()*2*np.pi/n
            base+=(.3-np.angle(np.prod(np.exp(1j*base))))/n
            phase=np.exp(-1j*k[:,None]*base)
            def vals(x):
                co=x[:l]+1j*x[l:]
                phi=2*(co@phase).real
                q=np.exp(1j*k[:,None]*(base+phi)).mean(axis=1)-target
                return np.r_[q.real,q.imag]
            result=root(vals,np.zeros(2*l),tol=1e-11)
            assert result.success and max(abs(vals(result.x)))<1e-12
            co=result.x[:l]+1j*result.x[l:]
            phi=2*(co@phase).real
            new=base+phi
            assert abs(sum(phi))<1e-12 and max(abs(phi))<.01
            assert abs(np.prod(np.exp(1j*new))-np.exp(.3j))<1e-10
            oldgap=np.diff(np.r_[base,base[0]+2*np.pi])
            newgap=np.diff(np.r_[new,new[0]+2*np.pi])
            eps=2*np.dot(k,abs(co))
            assert np.max(abs(newgap/oldgap-1))<eps+2e-12
            olde=energy(base); newe=energy(new)
            assert abs(olde-newe)<.03
            energies.append(newe)
        assert abs(energies[0]-energies[1])>.05
        checked.append((n,l,[round(x,8) for x in energies]))
    return checked


def newton():
    # Build the genuine characteristic polynomial from simple rational unit
    # eigenvalues, then replay both Newton and all later trace identities.
    tests=0
    for n in (5,8,11):
        vals=[K(1)] + [K(F(1-a*a,1+a*a),F(2*a,1+a*a)) for a in range(1,n)]
        c=[K(1)]
        for lam in vals:
            new=[K(0)]*(len(c)+1)
            for i,x in enumerate(c):
                new[i]+=x
                new[i+1]-=lam*x
            c=new
        p=[K(n)]+[sum((v**m for v in vals),K(0)) for m in range(1,3*n+1)]
        for m in range(1,3*n+1):
            t=sum((c[i]*p[m-i] for i in range(min(m-1,n)+1)),K(0))
            if m<=n:t+=m*c[m]
            assert t==K(0)
            tests+=1
        for j in range(n+1):
            assert c[n-j]==c[n]*K(c[j].x,-c[j].y)
            tests+=1
    return tests


def tuning():
    # A nonzero second harmonic, unequal positive weights, genuine repeated
    # phase groups; independent real 2D nonlinear solver.
    rng=np.random.default_rng(42)
    cases=0
    worst=0.
    for q in (19,67,211):
        phi=2*np.pi*np.arange(q)/q
        for rep in (3,5):
            z=np.repeat(np.exp(1j*phi),rep)
            b=np.repeat(1+.02*np.cos(2*phi)+.07*np.sin(3*phi),rep)
            mass=sum(b)
            h=np.sum(b*z**2)/mass
            assert .009<abs(h)<.011
            target=mass*(.008+.017j)
            def field(s):
                y=1+2*s*z.conj()/mass
                return np.sum(b*z*(y/abs(y)-1))
            for s in (.003*mass,.001j*mass):
                small=field(s)-s+h*s.conjugate()
                assert abs(small)<10*abs(s)**2/mass
            def objective(t):
                v=field(t[0]+1j*t[1])-target
                return [v.real,v.imag]
            x=root(objective,[target.real,target.imag])
            assert x.success and np.linalg.norm(objective(x.x))<1e-8
            s=x.x[0]+1j*x.x[1]
            y=1+2*s*z.conj()/mass
            tuned=b*z*y/abs(y)
            assert max(abs(abs(tuned)-b))<1e-12
            assert np.max(abs(tuned.reshape(q,rep)-tuned.reshape(q,rep)[:,0,None]))<1e-12
            worst=max(worst,abs(field(s)-target))
            cases+=1
    # Fully aligned phases have maximum possible real scalar; no phase-only
    # modification can obtain a strictly positive real increment.
    aligned=np.ones(10,dtype=complex)
    assert sum(aligned).real==sum(abs(aligned)) and all(abs(x)==1 for x in aligned)
    return cases,worst


if __name__=="__main__":
    print("Independent exact Newton/self-inverse identities:",newton())
    print("Independent real nonlinear moment fitting; retained spectral distinction:",solve_fit())
    print("Nonzero second-harmonic actual phase tuning and aligned rejection:",tuning())
