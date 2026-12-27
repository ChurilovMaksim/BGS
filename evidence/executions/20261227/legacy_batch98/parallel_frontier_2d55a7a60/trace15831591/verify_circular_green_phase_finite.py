"""Finite algebra/numerics for the conductor and single-void selection proofs.
No network/repository writes. These fixtures do not evaluate the true fixed-coupling tower.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import itertools, math
import numpy as np
from scipy.special import roots_legendre
from scipy.linalg import eigvalsh
from scipy.integrate import quad

def rho(x,a):
    sa=np.sin(a/2)
    return np.cos(x/2)/np.sqrt(sa*sa-np.sin(x/2)**2)
def G(x,a):
    return np.pi+2*np.arcsin(np.sin(x/2)/np.sin(a/2))
def invG(z,a):
    return 2*np.arcsin(np.sin(a/2)*np.sin((z-np.pi)/2))

def check_balanced_force():
    n=8192;t=np.pi*(1+np.arange(n)*2)/n
    eq=0.;ma=0.
    for a in [.7,1.3,2.4]:
        S=np.sin(a/2);psi=invG(t,a)
        ar=quad(lambda u:float(rho(u,a)), -a,a,epsabs=1e-9,limit=400)[0]/(2*np.pi)
        assert abs(ar-1)<1e-9
        for frac in [0,.14,.42,-.75,.9]:
            x=frac*a
            # Midpoint quadrature against the exactly uniform theta. Avoid duplicate diagonal.
            d=.5*(rho(x,a)/np.tan((G(x,a)-t)/2)-1/np.tan((x-psi)/2))
            ma=max(ma,abs(d.mean())); assert abs(d.mean())<2e-6
        # Boundary law Re H for fixed regular probes; clamp angular errors by avoiding walls.
        p=np.array([0,.17*a,-.8*a,.9*a,-.98*a, (a+np.pi)/2,-(a+np.pi)/2])
        z=(1-1.e-10)*np.exp(1j*p);C=(1-z)/(1+z)
        H=1/np.sqrt(S*S+(1-S*S)*C*C)
        val=np.zeros_like(p);ok=abs(p)<a;val[ok]=rho(p[ok],a)
        eq=max(eq,float(np.max(abs(H.real-val))));assert np.max(abs(H.real-val))<1e-6
    return {'material force quadrature max':ma,'H-boundary residual':eq}

def check_cell_rephase():
    rng=np.random.default_rng(20261227)
    m=d=41;N=m*d;q=5;a=1.1;k=np.arange(1,q+1)
    # single seeded unitary-circle sample; QR phases make the parent Haar
    Z=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
    Qm,R=np.linalg.qr(Z);U=Qm*(R.diagonal()/abs(R.diagonal())).conjugate()[None,:]
    th=np.mod(np.angle(np.linalg.eigvals(U)),2*np.pi);u=invG(th,a)
    h=2*np.pi*np.arange(d)/d;j=np.arange(1,q+1)
    def bm(x): return np.column_stack([np.ones(len(x)),*itertools.chain.from_iterable((-np.sin(r*x),np.cos(r*x)) for r in j)])
    b=bm(h); gram=b.T@b/d
    assert np.max(abs(gram-np.diag([1]+[.5]*2*q)))<1e-13
    dj=np.exp(1j*np.outer(j,u/d)).mean(1)
    desired=(rng.uniform(-1,1,q)+1j*rng.uniform(-1,1,q))*1e-4 # synthetic small traces
    tar=desired/dj;alpha=np.zeros(2*q+1)
    for it in range(10):
        shift=b@alpha; t=h+shift;cur=np.exp(1j*np.outer(j,t)).mean(1)
        v=np.array([shift.mean(),*itertools.chain.from_iterable(((z.real-z0.real)/r,(z.imag-z0.imag)/r) for z,z0,r in zip(cur,tar,j))])
        alpha-=np.linalg.solve(gram,v)
    shift=b@alpha; arr0=(h[:,None]+u[None,:]/d).ravel()
    arr1=(h[:,None]+shift[:,None]+u[None,:]/d).ravel()
    err=float(max(abs(np.exp(1j*np.outer(j,arr1)).mean(1)-desired)))
    deter=abs(np.exp(1j*(arr1-arr0).sum())-1)
    assert err<1e-13 and deter<1e-10
    # positivity of inter-cell material buffer under small C1 deformation
    sep=np.diff(np.r_[h+shift,2*np.pi+shift[0]])
    assert min(sep)-2*a/d>.04
    eps=float(sum(r*np.hypot(alpha[2*r-1],alpha[2*r]) for r in j))
    far=0;ratioerr=0
    for i in [0,5,17,40]:
        for dx in [-.9*a/d,0,.7*a/d]:
            xold=h[i]+dx; xnew=xold+shift[i]
            mask=np.repeat(np.arange(d)!=i,m)
            h0=np.sum((np.pi/N)/np.tan((xold-arr0[mask])/2))
            h1=np.sum((np.pi/N)/np.tan((xnew-arr1[mask])/2))
            far=max(far,abs(h1-h0));assert abs(h1-h0)<5*eps*np.log(d)
        # Exact periodic chord factor through all d copies of one label
        x=1.789/N+h[i]; z=u[0]/d
        c1=np.prod(np.abs(np.exp(1j*x)-np.exp(1j*(h+z))))
        c0=abs(np.exp(1j*d*x)-np.exp(1j*d*z));ratioerr=max(ratioerr,abs(c0-c1))
    assert ratioerr<1e-10
    return {'cell gram residual':float(np.max(abs(gram-np.diag([1]+[.5]*2*q)))),'target trace residual':err,'det residual':deter,'force vs epsilon*log d':float(far/(eps*np.log(d))),'cyclotomic product residual':float(ratioerr)}

def check_void():
    # .5 * int_0^1 int_0^1 (x-y)^2 dxdy /3 = 1/36
    assert (Q(1,2)*(Q(2,3)-Q(1,2))/3)==Q(1,36)
    x,w=roots_legendre(64);x=(x+1)/2;w=w/2;root=np.sqrt(w)
    def void(L):
        M=L*np.sinc(L*(x[:,None]-x[None,:]))*root[:,None]*root[None,:]
        mu=np.clip(eigvalsh(M),0,1.);return np.prod(1-mu)
    coeff=[(void(t)-1+t)/t**4 for t in [.14,.07,.035]]
    assert abs(coeff[-1]-np.pi**2/36)<.001
    def V(t): return void(t)
    v=V(1);margins=[]
    for p,m1,m2 in [(1/2,0,2.),(.25,.25,1.25),(.4,.1,1.45),(.5,.2,1.4)]:
        assert p*m1+(1-p)*m2<=1+1e-10
        x0=p*V(m1)+(1-p)*V(m2)-v;margins.append(x0);assert x0>0
    return {'repulsion coefficients':coeff,'exact coefficient over pi^2':'1/36','void Jensen min gap':min(margins)}

if __name__=='__main__':
    print(check_balanced_force());print(check_cell_rephase());print(check_void())

