"""Finite witness replay, not an asymptotic proof. Fixed-seed, capped dimensions,
exact rational bootstrap + algebraic gauge/phase/Dirichlet and heat controls.
Explicit require() survives Python optimization."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import json, math, sys
import numpy as np
from itertools import product

def require(condition, label):
    if not condition: raise RuntimeError(label)
def norm(a): return float(np.linalg.norm(a))
def phase(t): return np.exp(2j*np.pi*t)
rng=np.random.default_rng(20270101)
out={"scope":"finite controls only; no native broad rank or BGS closure"}
maxima={}
counts={}
def check(label, error, tol=1e-10):
    require(error<=tol,(label,error,tol))
    maxima[label]=max(maxima.get(label,0.0),float(error))
    counts[label]=counts.get(label,0)+1
L=np.array([[3.,-4.],[-2.,3.]])
lam=3+2*math.sqrt(2)
Ps=(lam*np.eye(2)-L)/(lam-1/lam)
Pu=np.eye(2)-Ps
for N in (3,5,7,9,17):
    m=(N+1)//2
    labels=list(product(range(N),repeat=2))
    def sig(a,b): return a[1]*b[0]-a[0]*b[1]
    def W(k):
        a,b=map(int,k); a%=N; b%=N
        X=np.roll(np.eye(N,dtype=complex),a,axis=0)
        return phase((m*a*b)%N/N)*X@np.diag(phase(b*np.arange(N)/N))
    # Smooth exact deck-covariant gauge, stress coupling (not literal BGS).
    seeds=((1,0),(0,1),(1,1))
    def V(x):
        A=np.zeros((N,N),complex)
        for i,k in enumerate(seeds):
            Z=phase(sig(x,k)/N)*W(k)
            A+=(i+1)*(Z+Z.conj().T)/10
        eig,U=np.linalg.eigh(A)
        return (U*phase(.018*N*eig))@U.conj().T
    def S(s,x): return V(x)@V(x+s).conj().T
    def T(u,x): return V(x)@V(x+u).conj().T
    def H(b,x):
        sb,ub=Ps@b,-Pu@b
        return S(sb,x)@W(b)@T(ub,x).conj().T
    for _ in range(12):
        x=rng.uniform(-1,1,2); b=rng.integers(-N,N+1,2); e=rng.integers(-N,N+1,2)
        vb=V(x)@W(b)@V(x).conj().T
        hb=H(b,x); he=H(e,x+Ps@b); hbe=H(b+e,x)
        chk=abs(np.trace(hb.conj().T@vb))/N
        check("gauge_holonomy",abs(1-chk))
        expected=S(Ps@b,x)@he@S(Ps@b,x).conj().T@hb
        check("shifted_groupoid",abs(1-abs(np.trace(hbe.conj().T@expected))/N))
        de=np.trace(hb)/N
        check("gauge_fourier_atom",abs(abs(de)**4-int(np.all(b%N==0))))
    # Actual frame lower bound and exact residue formula at arbitrary radii.
    for R in (1,2,N,N+2):
        residue=np.zeros((N,N),float)
        for a,b in product(range(-R,R+1),repeat=2):
            residue[a%N,b%N]+=1/(2*R+1)**2
        expected=N**4*np.sum(residue**2)
        check("probability_mass",abs(np.sum(residue)-1))
        require(expected>=N*N-1e-8,"gauge coherent lower bound")
        if R<=2:
            x=np.array([.31,.27]); zs=[H(np.array(b),x) for b in product(range(-R,R+1),repeat=2)]
            actual=sum(abs(np.trace(A.conj().T@B))**4 for A in zs for B in zs)/len(zs)**2
            check("gauge_frame_exact",abs(expected-actual),1e-8)
    # Exact magnetic form and total-character symmetry in normalized Weyls.
    if N<=9:
        U0,_,V0=np.linalg.svd(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))
        U=U0@V0
        wb=np.stack([W(c).reshape(-1)/np.sqrt(N) for c in labels],axis=1)
        q=wb.conj().T@np.stack([(U@W(c)@U.conj().T).reshape(-1)/np.sqrt(N) for c in labels],axis=1)
        index={v:i for i,v in enumerate(labels)}
        def refl(i,r):
            c=labels[i];return index[((r[0]-c[0])%N,(r[1]-c[1])%N)]
        for r in labels[:min(N*N,31)]:
            j=[refl(i,r) for i in range(N*N)]
            B=q*q[np.ix_(j,j)]
            w=np.abs(B); z=np.ones_like(B);np.divide(B,w,out=z,where=w>0)
            x=rng.normal(size=N*N)+1j*rng.normal(size=N*N);x/=np.linalg.norm(x)
            left=1-np.vdot(x,B@x).real
            right=.5*np.sum(w*np.abs(x[:,None]-z*x[None,:])**2)+np.sum((1-.5*(w.sum(0)+w.sum(1)))*abs(x)**2)
            check("magnetic_dirichlet",abs(left-right))
            require(np.max(w.sum(0))<=1+1e-10 and np.max(w.sum(1))<=1+1e-10,"magnetic subbistochastic")
            require(np.all(np.abs(np.diag(B))-np.real(np.diag(B))+1e-12>=np.imag(np.diag(B))**2/2),"diagonal imaginary bound")
# Exact rational adaptive bootstrap and improved neutral rank exponents.
a=F(501,1000); path=[str(a)]
for _ in range(7):
    a=a/2+F(75,10000);path.append(str(a))
require(a<F(2,100),"charge bootstrap")
require(F(76,100)+2*F(2,100)==F(80,100)<1,"optimized rank")
require(F(92,100)+2*F(2,100)==F(96,100)<1,"conservative rank")
# Partition arc Sylvester bound from scalar subtraction.
for _ in range(100):
    gap=rng.uniform(.001,.08); a0=phase(0); b0=phase(gap)
    d=abs(a0-b0)
    A=np.diag(phase(rng.uniform(-d/100,d/100,4)))
    B=np.diag(phase(gap+rng.uniform(-d/100,d/100,5)))
    X=rng.normal(size=(4,5))+1j*rng.normal(size=(4,5))
    Y=A@X-X@B
    op=lambda A:np.linalg.norm(A,2)
    width=op(A-a0*np.eye(4))+op(B-b0*np.eye(5))
    require(d>width and op(X)<=(op(Y)/(d-width))+1e-10,"arc subtraction")
# Adverse: a genuinely coherent low-rank mode disappears by diagonal pinching.
d=23;t=5.
full=1+(d-1)*math.exp(-t)
pinched=d*math.exp(-t*(1-1/d))
require(full>pinched+.5,"wrong pinching upper bound must fail")
out.update(counts=counts,max_errors=maxima,bootstrap=path,pinching={"full":full,"pinched":pinched},status="PASS")
print(json.dumps(out,sort_keys=True))
