"""Finite exact/rational and numerical checks of the replica Fisher and local Neumann theorems; no asymptotic inference."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Fr
from itertools import combinations as cmb, product, permutations 
import math, json, cmath
import numpy as np
rng=np.random.default_rng(20270101)
stats={}
# Exact origin endpoint transport on circles, integer fixtures with continuous shift represented by mid-bins.
cross=0; wrong_indep=0
for D in (7,11,17,29):
    for _ in range(28):
        x=rng.integers(D,size=D); y=rng.integers(D,size=D)
        for L in (1,2,D//2):
            c=lambda a,p: int(np.sum((p-a)%D < L))
            dx=np.minimum(abs(x-y),D-abs(x-y))
            d=sum(abs(c(a,x)-c(a,y)) for a in range(D))
            assert d<=2*int(dx.sum())
            if sum(abs(c(a,x)-c((a+1)%D,x)) for a in range(D))>0:wrong_indep+=1
            cross+=1
stats['crossing']=[cross,wrong_indep]; assert wrong_indep>100
# Concavity / cyclic lifts; no proximity restriction, include colliding centers and global translations.
drift=0; worst=0.
for n in (3,5,7,9,13,17,25):
    for _ in range(60):
        x=np.sort(rng.random(n))*n+rng.normal()*n; y=np.sort(rng.random(n))*n+rng.normal()*n
        def b(a):
            p=np.pi*(a[:,None]-a[None,:])/n; np.fill_diagonal(p,np.pi/2)
            return np.pi/n*(1/np.tan(p)).sum(1)
        v=np.dot(x-y,b(x)-b(y));assert v<1e-7
        assert abs(b(x).sum())<1e-6
        dh=(x-y)[:,None]-(x-y)[None,:]
        tx=np.pi/n*(x[:,None]-x[None,:]); ty=np.pi/n*(y[:,None]-y[None,:])
        np.fill_diagonal(tx,np.pi/2);np.fill_diagonal(ty,np.pi/2)
        pair=.5*np.pi/n*np.sum(dh*(1/np.tan(tx)-1/np.tan(ty)))
        assert np.isclose(v,pair,rtol=2e-10,atol=2e-7);drift+=1
stats['cotangent_pairs']=drift
# CUE Fredholm Bernoulli counts vs explicit Fourier finite sums, including the fourth-cumulant and window bounds.
freq=0; cms=[]
for n in (3,5,7,9,13,17,25,41,63,101):
    for L in sorted(set([.5,1.]+list(range(2,min(11,n//2)+1))+[n//2])):
        k=np.arange(n); d=k[:,None]-k[None,:]; gram=L/n*np.sinc(L*d/n)
        b=np.linalg.eigvalsh(gram);assert np.min(b)>-2e-12 and b.max()<1+2e-12
        z=np.array([1.])
        for lam in np.clip(b,0,1): z=np.convolve(z,[1-lam,lam])
        freq+=1;h=np.arange(1,n)
        var=L-L**2/n-2*np.sum((n-h)*(np.sin(np.pi*h*L/n)/h/np.pi)**2)
        assert np.isclose(var, np.inner(b,1-b),atol=2e-12)
        if L>=2 and L==int(L): assert var >= math.log((L+1)/2)/np.pi**2-1e-12
        pm=np.convolve(z,z[::-1]); d=np.arange(-n,n+1);v=2*var; D=np.dot(pm,abs(d)); e4=np.dot(pm,d**4)
        assert e4<=3*v*v+v+1e-8 and D>=np.sqrt(v/(3+1/v))-1e-10
        assert np.isclose(v,np.dot(pm,d**2));assert abs(z.sum()-1)<2e-12
        if n==41 and L in (1.,5,10):cms.append([int(L),round(var,9),round(D,9)])
stats['CUE_count_checks']=freq; stats['N41_CUE_reference_not_physical']=cms
# Arbitrary complex antisymmetric mixtures, noncommuting position window and P. Direct diagonal count law / CAR.
fock=0; near=0; fail_linear=0
def complexn(shape):return rng.standard_normal(shape)+1j*rng.standard_normal(shape)
def orth(d):
    u,r=np.linalg.qr(complexn((d,d))); return u
for d in range(3,9):
    for n in range(1,min(4,d-1)+1):
        ids=list(cmb(range(d),n)); low=list(cmb(range(d),n-1)); L=len(ids)
        a=np.zeros((d,len(low),L))
        for t,I in enumerate(ids):
            for j,i in enumerate(I): a[i,low.index(I[:j]+I[j+1:]),t]=(-1)**j
        for rep in range(9):
            V=orth(d)[:,:n]; P=V@V.conj().T; Q=np.eye(d)-P; occ=np.array([np.linalg.det(V[list(I)]) for I in ids])
            if rep%3==0:
                v=complexn((L,2));rho=v@v.conj().T;rho=rho/rho.trace()
            else:
                e=10.**(-1-rep/2);v=complexn(L);v-=occ*np.vdot(occ,v);v/=np.linalg.norm(v)
                p=np.sqrt(1-e*e)*occ+e*v;rho=np.outer(p,p.conj());near+=1
            gamma=np.einsum('iab,bc,jac->ij',a,rho,a)
            assert np.isclose(gamma.trace().real,n)
            T=np.diag((rng.random(d)<.48).astype(float))
            cc=np.array([int(T.diagonal()[list(I)].sum()) for I in ids])
            out=np.bincount(cc,weights=rho.diagonal().real,minlength=n+1)
            ref=np.bincount(cc,weights=abs(occ)**2,minlength=n+1)
            dist=abs(np.cumsum(out-ref)).sum()
            aa=max(0.,np.trace(gamma@Q@T@Q).real);h=max(0.,np.trace((P-P@gamma@P)@T).real)
            c0=max(0.,np.trace(gamma@P@T@P).real)
            assert dist<=2*np.sqrt(aa*c0)+aa+h+3e-10
            if dist>2*(aa+h)+1e-10:fail_linear+=1
            fock+=1
stats['noncommutative_count_W1']=[fock,near,fail_linear];assert fail_linear>10
# Exact particle-hole / Neumann kinetic interpolation and chemical-potential cubic, brute occupation subsets.
occ_checks=0;frac_checks=0
for d in range(1,11):
    for I in cmb(range(d+6),d):
        r=sum(j>=d for j in I);de=sum(j*j for j in I)-sum(j*j for j in range(d))
        assert de>=(2*d-1)*r*r;occ_checks+=1
    for j in range(d):
        for u in (Fr(1,5),Fr(1,3),Fr(2,3),Fr(4,5)):
            r=j+u; excess=(2*d-1)*((1-u)*j*j+u*(j+1)**2)
            assert excess>=(2*d-1)*r*r;frac_checks+=1
for d in range(1,21):
    for m in range(51):
        x=Fr(m,d)
        assert x**3-3*x+2==(x-1)**2*(x+2)
stats['neumann_sea']=[occ_checks,frac_checks,20*51]
# Sectorwise mass-weighted backward estimate: pack labeled successes, negative unlabelled overlap warning.
block=0
for _ in range(250):
    N=int(rng.integers(10,220)); nbin=int(rng.integers(2,30)); cnt=np.zeros((N,nbin),int); rr=[]
    for i in range(N):
        r=int(rng.integers(1,140));rr.append(r);J=min(nbin,max(1,math.ceil(2*np.sqrt(r))))
        a=int(rng.integers(nbin)); arr=(a+rng.integers(J,size=(r+1)//2))%nbin
        cnt[i]=np.bincount(np.concatenate([arr,rng.integers(nbin,size=r//2)]),minlength=nbin)
    rr=np.array(rr);z=cnt.sum(0)
    for q,R in ((1,4),(2,9),(3,16),(4,36),(5,100)):
        b=1/12
        cost=np.sum(np.where((rr[:,None]>=R)&(cnt>=b*np.sqrt(rr)[:,None]),cnt.astype(float)**q,0))
        assert cost+1e-10>= b**(q-1)/4*np.sum(rr[rr>=R].astype(float)**((q+1)/2))
        assert cost<=np.sum(np.where(z>=b*np.sqrt(R),z.astype(float)**q,0))+1
        block+=1
stats['disjoint_block_mass_checks']=block
# Nonuniform Neumann projector vs explicit cosine sum, boundary and bulk fixtures.
neus=0
for L in (5,9,21,51,101,501,2049):
    for u,v in [(0,0),(L,L),(0,L)]+list(rng.uniform(.25,L-.25,(19,2))):
        k=np.arange(1,L); direct=(1+2*np.inner(np.cos(np.pi*k*u/L),np.cos(np.pi*k*v/L)))/L
        def diric(z):
            return 2*L-1 if abs(np.sin(z/2))<1e-13 else np.sin((L-.5)*z)/np.sin(z/2)
        formula=(diric(np.pi*(u-v)/L)+diric(np.pi*(u+v)/L))/(2*L)
        assert abs(formula-direct)<2e-12 and abs(formula)<=2+1e-12; neus+=1
stats['neumann_cosine_kernel']=neus
print(json.dumps(stats,indent=2,sort_keys=True))
