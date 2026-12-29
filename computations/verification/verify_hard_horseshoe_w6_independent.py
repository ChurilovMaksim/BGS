"""Independent finite plateau, stopped-hole and marked damping guards for dcc7c4d0."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import math
import mpmath as mp
import numpy as np
rng=np.random.default_rng(413246)
# Exact rational majority hard indicator bounds and root product (arbitrary proper repeats).
checks=0
for M in [3,5,11,21,31]:
    B=lambda t:sum(Q(math.comb(M,j))*t**j*(1-t)**(M-j) for j in range((M+1)//2,M+1))
    for t in [Q(i,1000) for i in [0,1,7,11,43,100,300]]:
        f=B(t);g=B(1-t);assert 0<=f<=1 and f+g==1
        # Integer stronger ceil M/2 bound avoids fractional exponent.
        assert f<=2**M*t**((M+1)//2)
        for m in [1,2,7,37]:
            high=[g]*m;low=high.copy();low[(m-1)//2]=f
            err=1-math.prod(high);assert err<=m*f and math.prod(low)<=f
            checks+=1

# Exact rational exponents feasible for arbitrary tiny tangent Holder b0.
exponents=0
for b0 in [Q(1,2),Q(1,10),Q(1,100),Q(1,10**5),Q(1,10**20)]:
    d=b0/1000;A0=Q(1,2)+d;sig=Q(1,2)+2*d;asq=Q(1,2)+5*d;k=d;mu=d;q=Q(1,2)-10*d
    assert Q(1,2)<A0<sig<asq-k-mu and asq<Q(2,3)
    assert 1-asq-k>mu and q<min(asq,1-asq)-k
    assert q*(1+b0)>A0 and q*b0>2*asq-1 and 3*min(asq,1-asq)-1-k>0
    A1=(Q(1,2)+A0)/2;gamma1=Q(1,5)
    assert Q(1,2)<A1<A0<sig and 2*gamma1<1<2*A1
    assert min(A1,1-gamma1)-max(gamma1,1-A1)>0
    exponents+=1

# Complex majority derivative envelope by direct polynomial differentiation at shrinking strip.
mp.mp.dps=80;complexchecks=0
for M in [5,13,21,55,101]:
    for x in [Q(0),Q(1,3),Q(1,2),Q(99,100),Q(1)]:
        for eps in [Q(1,10**4),Q(1,10**8),Q(1,10**12)]:
            z=mp.mpc(mp.mpf(x.numerator)/x.denominator,mp.mpf(eps.numerator)/eps.denominator);L=abs(z)+abs(1-z)
            poly=lambda z:sum(mp.binomial(M,j)*z**j*(1-z)**(M-j) for j in range((M+1)//2,M+1))
            assert abs(poly(z))<=L**M+mp.mpf('1e-70')
            for k in [1,2,3]:
                assert abs(mp.diff(poly,z,k))<=2**k*M**k*L**(M-k)+mp.mpf('1e-65')
            complexchecks+=1

# Fixed-hole bare irrational line: uniform finite torus cover by sampling dense line segment.
# Direct finite-grid witness only; irrational-line compact density is analytic.
grid=71;mesh=np.stack(np.meshgrid(np.arange(grid)/grid,np.arange(grid)/grid),axis=-1).reshape(-1,2)
line=np.array([1.,math.sqrt(2.)]);samples=np.arange(0.,200.,.005)[:,None]*line
for hole in [(0.117,.23),(.812,.713),(.25,.91)]:
    # Distances modulo torus from sample points to each grid point's desired hole.
    todo=np.ones(len(mesh),bool)
    for s in samples[::2]:
        rem=(mesh[todo]+s-np.array(hole)+.5)%1-.5;idx=np.flatnonzero(todo);todo[idx[np.max(abs(rem),axis=1)<.021]]=False
        if not np.any(todo):break
    assert not np.any(todo)
# A fixed margin extends grid cover to every starting point (mesh covering radius<.008).
assert 1/(2*grid)+.021<.03

# Arbitrary chronological unitaries + noncommuting positive damping, middle normalization and loss telescope.
damp=0
for n in [3,7,11,17]:
  for L in [2,5,11,21]:
    for _ in range(10):
        Qm=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        eig=1-rng.uniform(0,.01,n);D=(Qm*eig)@Qm.conj().T;B=(Qm*np.sqrt(1-eig))@Qm.conj().T
        word=[np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0] for _ in range(2*L+2)]
        w=[rng.normal(size=n)+1j*rng.normal(size=n)];w[0]/=np.linalg.norm(w[0]);loss=[]
        for V in word:
            u=V@w[-1];w.append(D@u);le=np.linalg.norm(u)**2-np.linalg.norm(w[-1])**2
            assert np.linalg.norm((np.eye(n)-D)@u)**2<=le+1e-12
            assert np.linalg.norm(B@u)**2<=le+1e-12
            loss.append(le)
        delta=sum(loss);assert abs(delta-(1-np.linalg.norm(w[-1])**2))<1e-12
        if delta>=.5:continue
        middle=L+1;v={0:w[middle]/np.linalg.norm(w[middle])}
        for j in range(1,L+1):
            v[j]=word[middle+j-1]@v[j-1];v[-j]=word[middle-j].conj().T@v[1-j]
        err=sum(np.linalg.norm(B@v[j])**2 for j in range(-L,L+1));assert err<=100*(L+1)**2*delta+1e-12
        for j in range(-L,L+1):assert np.linalg.norm(v[j]-w[middle+j])<=3*math.sqrt((L+1)*delta)+1e-12
        damp+=1

print('PASS exact majority/root-product',checks,'strict exponents',exponents,'shrinking-strip complex polynomial',complexchecks,'three fixed-hole irrational mesh covers','chronological damping',damp)
print('Finite guards only, not simulation of physical saddle/FUP or full exact W6 transfer.')
