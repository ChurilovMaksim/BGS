"""Independent localized spectral-flow and actual relative-kick differentiation guards, 19a0e599."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math
import numpy as np
rng=np.random.default_rng(413243)
# A smooth-enough localized flux test f(u) with total integral 2*pi (cosine window).
# The analytic source uses C-infinity; C1 cosine window here suffices for exact trace identity on fixtures.
a=.23

def flux(u):
    z=(u-np.pi+np.pi)%(2*np.pi)-np.pi
    return np.where(abs(z)<a,np.pi/a*(1+np.cos(np.pi*z/a)),0.)

def G(u):
    u=np.asarray(u)%(2*np.pi);z=u-np.pi
    area=np.where(z<=-a,0.,np.where(z>=a,2*np.pi,np.pi/a*(z+a+a/np.pi*np.sin(np.pi*z/a))))
    return area-u

paths=0;checks=0
for n in [7,11,17,31,53]:
  for d in [1,2,-1,-2,max(1,n//3),-max(1,n//3)]:
    I=np.eye(n);h=np.zeros(n);h[:abs(d)]=np.sign(d);base=2*np.pi*d/n;v=2*np.pi*h-base
    assert abs(sum(v))<1e-12
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=(A+A.conj().T)/2;lam,Q=np.linalg.eigh(A);lam/=max(abs(lam))
    # Conjugation can be noncommuting without changing the trace flux contributions.
    def phase(t):return base+v*t
    def obj(t):return np.sum(G(phase(t)))
    assert abs(obj(0)+2*np.pi*d)<1e-10 and abs(obj(1))<1e-10
    for t in rng.uniform(.03,.97,9):
        E=np.exp(1j*phase(t));V=(Q*np.exp(1j*t*lam))@Q.conj().T
        VP=(Q*(1j*lam*np.exp(1j*t*lam)))@Q.conj().T
        M=(V*E)@V.conj().T
        derivative=(VP*E)@V.conj().T+(V*(1j*v*E))@V.conj().T+(V*E)@VP.conj().T
        H=-1j*M.conj().T@derivative
        fM=(V*flux(phase(t)))@V.conj().T
        rhs=np.trace(fM@H).real
        assert abs(np.trace(H))<1e-11
        assert abs(rhs-np.dot(flux(phase(t)),v))<1e-10
        assert abs(rhs-(obj(t+1e-6)-obj(t-1e-6))/2e-6)<2e-5
        count=np.count_nonzero(flux(phase(t))>0)
        assert abs(rhs)<=np.linalg.norm(derivative,2)*count*2*np.pi/a+1e-10
        # True near-by unitary can have arbitrary non-diagonal perturbation;
        # count transferred by Hermitian min--max with strict larger arc.
        P=(Q*np.exp(1j*1e-5*lam))@Q.conj().T;M2=P@M
        assert np.linalg.norm(M2-M,2)<1.001e-5
        assert np.sum(np.linalg.eigvalsh((M2+M2.conj().T)/2)<=-math.cos(a)+2e-5)>=count
        checks+=1
    grid=np.linspace(0,1,10001);theta=base+np.outer(grid,v)
    rhs=(flux(theta)@v)
    assert abs(np.trapezoid(rhs,grid)-2*np.pi*d)<1e-4
    # signed branch flow, distinct cuts, endpoint angle sum from true phase lifts.
    for omega in [np.pi-.1,np.pi,np.pi+.08]:
        lift=lambda x:x-2*np.pi*np.floor((x+2*np.pi-omega)/(2*np.pi)+1e-12)
        assert abs(np.sum(phase(1)-lift(phase(1)))/(2*np.pi)-d)<1e-12
        assert abs(np.sum(lift(phase(0)))/(2*np.pi)-d)<1e-12
    paths+=1

# True ordinary Weyl Fourier Hamiltonian, uniform translated coefficients, relative derivative.
N=41;x=np.arange(N);I=np.eye(N);clock=np.diag(np.exp(2j*np.pi*x/N));shift=I[(x-1)%N]
def T(k):
    a,b=k;return np.exp(-1j*np.pi*a*b/N)*np.linalg.matrix_power(clock,a)@np.linalg.matrix_power(shift,b)
terms=[((1,2),.34+.1j),((3,-1),-.16j),((0,3),.25)]
def H(d):
    A=np.zeros((N,N),complex)
    for k,c in terms:
        M=c*np.exp(2j*np.pi*np.dot(k,d))*T(k);A+=M+M.conj().T
    return A

def expH(A,s):
    L,V=np.linalg.eigh(A);return (V*np.exp(1j*N*s*L))@V.conj().T
kick=0
for _ in range(50):
    base=rng.uniform(-1,1,2);d=rng.uniform(-1,1,2)*10**rng.uniform(-5,-1);A,B=H(base+d),H(base);s=float(rng.uniform(-.004,.004));P=expH(A,-s);Q=expH(B,s);Gk=P@Q
    deriv=1j*N*P@(B-A)@Q
    assert abs(np.linalg.norm(deriv,2)-N*np.linalg.norm(A-B,2))<1e-11
    fd=(expH(A,-s-1e-7)@expH(B,s+1e-7)-expH(A,-s+1e-7)@expH(B,s-1e-7))/(2e-7)
    assert np.linalg.norm(deriv-fd,2)<2e-6
    # Direct differentiated conjugated relative product E_j=P_ref* G P_ref, include commutator term.
    C=H(base[::-1]);P_ref=expH(C,s);X=1j*N*C
    E=P_ref.conj().T@Gk@P_ref
    dE=P_ref.conj().T@(deriv+Gk@X-X@Gk)@P_ref
    def EE(t):
        V=expH(C,t);return V.conj().T@expH(A,-t)@expH(B,t)@V
    assert np.linalg.norm(dE-(EE(s+1e-7)-EE(s-1e-7))/(2e-7),2)<5e-6
    kick+=1

print('PASS independent signed degenerate-path flux',paths,'localized derivative/minmax checks',checks,'true Fourier relative kick derivatives',kick)
print('Finite flux/differentiation guards only; actual terminal TRACE1308 corridor and uniform asymptotic speed are analytic.')
