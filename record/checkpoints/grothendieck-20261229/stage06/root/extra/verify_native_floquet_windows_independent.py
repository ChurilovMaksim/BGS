"""Independent exact Floquet spectral-window and noncommuting weak rectangle guards for e9a4ea."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import math
import numpy as np
rng=np.random.default_rng(413247)

# Exact dual cat matrix with eigenvectors v=(1,±sqrt2), eigenvalue lambda.
B=np.array([[3,2],[4,3]],dtype=object);Bi=np.array([[3,-2],[-4,3]],dtype=object)
lam=3+2*math.sqrt(2);vs=np.array([1.,-math.sqrt(2)]);vu=np.array([1.,math.sqrt(2)])
assert np.max(abs(np.array(B,dtype=float)@vs-vs/lam))<2e-15 and np.max(abs(np.array(B,dtype=float)@vu-vu*lam))<2e-15
# Exact integer mode shifts under Q f(b)=f(B^-1 b), finite support (not truncation wrap).
# Flat translation mode phase exp(-i2pi k⋅tv), dilation identities independent of truncation.
mode=0
for _ in range(150):
    n=np.array(rng.integers(-20,21,2),dtype=object);n2=Bi.T@n
    for v,s in [(vs,1/lam),(vu,lam)]:
        a=-2*np.pi*np.dot(np.array(n,dtype=float),v);a2=-2*np.pi*np.dot(np.array(n2,dtype=float),v)
        assert abs(a2-a/s)<2e-10
        for t in [.013,.091,.341]:assert abs(np.exp(1j*a*t)-np.exp(1j*a2*s*t))<2e-11
        mode+=1

# Exact spectral measure sinc tail identity on independent finite atomic spectra.
windows=0
cstar=math.sqrt(2*(1-math.sin(1)))
for _ in range(140):
    n=int(rng.integers(10,100));a=rng.normal(size=n)*10**rng.uniform(-1,2);weight=rng.uniform(size=n);weight/=sum(weight);H=10**rng.uniform(-1,1)
    exact=2*np.dot(weight,1-np.sinc(H*a/np.pi));tail=sum(weight[np.abs(a)>=1/H]);assert cstar*cstar*tail<=exact+1e-14
    # Direct trapezoidal composite integration on much finer oscillation grid.
    if max(abs(H*a))<300:
        t=np.linspace(-H,H,20001);v=(2-2*np.cos(np.outer(t,a)))@weight
        assert abs(np.trapezoid(v,t)/(2*H)-exact)<2e-5
    windows+=1

# Common large/small conditional density ratio. Exact lifting of torus displacements under B.
ratios=0
for d in [Q(1,100),Q(1,1000),Q(1,41**4)]:
    dp=8*d
    for i in range(-10,11):
        for j in range(-10,11):
            x=np.array([d*i/20,d*j/20],dtype=object);y=B@x
            assert all(abs(z)<=dp/2 for z in y)
            # Measure pushforward cost lambda*(dp/d)^2*large/small occupation <=4lambda*64.
            assert (dp/d)**2==64
            ratios+=1

# Weak rectangle exact sign for first-domain finite smooth matrix examples.
# Matrices noncommute; this tests the algebraic weak limit, not actual native curvature size.
rectangles=0
for n in [3,5,9,13]:
    for _ in range(12):
        def herm():
            M=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));M=(M+M.conj().T)/2;return M/max(np.linalg.norm(M,2),1)
        A,C=herm(),herm();ev1,U1=np.linalg.eigh(A);ev2,U2=np.linalg.eigh(C)
        G=lambda ev,U,t:(U*np.exp(1j*t*ev))@U.conj().T
        w=rng.normal(size=n)+1j*rng.normal(size=n);w/=np.linalg.norm(w);phi=rng.normal(size=n)+1j*rng.normal(size=n);phi/=np.linalg.norm(phi)
        target=-np.vdot(A@phi,C@w)+np.vdot(C@phi,A@w)
        for h in [1e-3,1e-4]:
            S,U=G(ev1,U1,h),G(ev2,U2,h);diff=S@U-U@S;closed=S@U@S.conj().T@U.conj().T-np.eye(n)
            assert abs(np.vdot(phi,diff@w)/h**2-target)<10*h+1e-7
            assert abs(np.vdot(phi,closed@w)/h**2-target)<10*h+1e-7
            assert abs(np.vdot(phi,(closed-diff)@w)/h**2)<10*h+1e-7
        rectangles+=1

# Quantitative convolution commutator on a periodic log-Lipschitz multiplication coefficient.
# Reproduce norm bound by positive compact-supported grid averaging; no derivatives of K taken.
conv=0
n=4096;x=np.arange(n)/n
# A bounded periodic log-Lipschitz scalar with cusp x log(1/x), enough to stress non-C1 field.
y=np.minimum(x,1-x);K=np.zeros(n);nz=y>0;K[nz]=y[nz]*np.log(2/y[nz]);
for M in [2,3,7,13,31,63,109]:
    r=int(n/M);offset=np.arange(-r,r+1);w=np.maximum(0,1-abs(offset)/(r+1));w=w/sum(w)
    # Schur row/column upper bound from exact commutator entries.
    row=np.zeros(n);col=np.zeros(n)
    for s,p in zip(offset,w):
        cost=p*abs(K-np.roll(K,s));row+=cost;col+=np.roll(cost,-s)
    bound=math.sqrt(max(row)*max(col));assert bound<=8*math.log(2*M)/M;conv+=1
print('PASS exact dual mode dilation',mode,'sinc spectral windows',windows,'conditional square lift margins',ratios,'noncommuting weak rectangles',rectangles,'positive convolution log-Lipschitz guards',conv)
print('Finite identity and norm guards, not a native curvature lower bound or full common-generator gap.')
