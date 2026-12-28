#!/usr/bin/env python3
"""Independent finite geometry, sparse true-kick derivatives and deck-sector trace controls.
Pass path to BGS checkout (default: ./BGS). No large-tower mixing inference from small matrices."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from pathlib import Path
from math import isqrt,ceil,log,sqrt
import sys
import numpy as np
from scipy.linalg import expm
bgs=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
sys.path.insert(0,str(bgs/'computations/verification'))
from replay_native_fgr_coordinate_audit import W,Mmat,anative
from replay_native_fgr_exact_cyclotomic_probe import scores
T=lambda v:(3*v[0]+2*v[1],4*v[0]+3*v[1])
Ti=lambda v:(3*v[0]-2*v[1],-4*v[0]+3*v[1])
def iterate(f,v,j):
    for _ in range(j):v=f(v)
    return v
native=scores(); odds=10**80; lam=3+2*sqrt(2)
seeds=[(1,0),(-1,0),(0,1),(0,-1)]
for n in [1,32,47,48,49,50,53,60]:
    N=41**n; top=2048*N
    def inside(v):
        q=top-odds*abs(v[0])
        return q>=0 and odds**2*v[1]**2<=2*q*q
    H=1+ceil(log(max(1,sqrt(2)*top/odds),lam))
    if n in [48,49]:
        geo=[]
        for x in range(-top//odds-1,top//odds+2):
            q=top-odds*abs(x)
            if q>=0:
                by=isqrt(2*q*q)//odds
                geo += [(x,y) for y in range(-by,by+1)]
        assert all(inside(v) for v in geo)
        lost={}
        for origin in geo:
            if origin==(0,0):continue
            u=origin
            for j in range(1,2*H+1):
                u=T(u)
                if not inside(u):break
            else:raise ArithmeticError('charged exact survival')
            lost[j]=lost.get(j,0)+1
        print('full first exits n, aperture, maxclock',n,len(geo),max(lost))
    for w in seeds:
        d=0;q=w
        while inside(q):q=T(q);d+=1
        assert d<=H and not inside(iterate(Ti,w,H))
        m=H+d; witnesses=[]
        for i in range(1,m+1):
            for wp in native:
                k=wp
                for z in range(m-i):
                    if not inside(k):break
                    k=T(k)
                else:
                    if all((t-u)%N==0 for t,u in zip(k,q)):witnesses.append((i,wp))
        assert witnesses==[(H,w)],(w,witnesses)
    print('native isolated rows n,H',n,H)
def wcoeff(X):
    N=X.shape[0];j=np.arange(N);f=np.empty((N,N),complex)
    for c in range(N):
        f[:,c]=np.fft.fft(X[j,(j+c)%N])/N*np.exp(-1j*np.pi*j*c/N)
    return f
N=41;A=anative(N,np.zeros((1,2)))[0]; M=Mmat(N); I=np.eye(N);pair=[((3,1),1/sqrt(2)),((1,-2),-1/sqrt(2))]
rng=np.random.default_rng(202612)
def rawrows(t):
    K=expm(1j*t*A)@M
    a=np.indices((N,N)); out={w:np.zeros((N,N),complex) for w in seeds}
    for v,z in pair:
        B=K@W(N,v)@K.conj().T; C=B.conj().T;ff=wcoeff(B);gg=wcoeff(C)
        for w in seeds:out[w]+=z*ff*gg[(w[0]-a[0])%N,(w[1]-a[1])%N]
    return out
a=np.indices((N,N)); yplus=rawrows(1e-5);yminus=rawrows(-1e-5)
for w in seeds:
    Z=np.zeros((N,N),complex);U=W(N,w);g=complex(*native[w])/4000
    for v,z in pair:
        B=M@W(N,v)@M.conj().T; C=B.conj().T; ix=((w[0]-a[0])%N,(w[1]-a[1])%N)
        Z+=z*1j*g*(wcoeff(U@B-B@U)*wcoeff(C)[ix]+wcoeff(B)*wcoeff(U@C-C@U)[ix])
    err=np.linalg.norm((yplus[w]-yminus[w])/(2e-5)-Z)
    assert err<1e-10
    print('actual native N=41 derivative',w,'norm',np.linalg.norm(Z),'error',err)
# Independent sector/physical-coset DFT equality for a *toy finite-degree kick* in
# actual coordinate Weyls. Its supports are the four axes, so G={ell(k)<=5/4}
# closes all degree-one cyclic histories and has no one-step internal alias at N=7.
N=7;m=3;beta=.37;labels=list(product(range(N),repeat=2));idx={v:i for i,v in enumerate(labels)}
Warr=[W(N,v) for v in labels];M=Mmat(N); rawk={}; vals={w:complex(*native[w])/4000 for w in seeds}
for w in [(0,0)]+seeds:
    arr=np.empty((N*N,N*N),complex);U=W(N,w)
    for j,d in enumerate(labels):
        X=M@Warr[j]@M.conj().T;Y=X if w==(0,0) else 1j*beta*vals[w]*(U@X-X@U)
        arr[:,j]=wcoeff(Y).ravel()
    rawk[w]=arr
Q=sum(rawk.values()); Tarr=np.array([[3,2],[4,3]],int);D=np.linalg.matrix_power(Tarr.T,m)-np.eye(2,dtype=int);det=int(round(np.linalg.det(D)));Dadj=np.array([[D[1,1],-D[0,1]],[-D[1,0],D[0,0]]]);P=abs(det)
K=np.array([v for v in product(range(P),repeat=2) if np.all((D@v)%P==0)]); assert len(K)==P
geom=[(0,0)]+seeds; tr=[]
# All five input Fourier labels have no internal aliases under one allowed innovation.
for k,q,w in product(geom,geom,[(0,0)]+seeds):
    v=np.array(T(k))+w; assert (np.all((v-q)%N==0)==np.array_equal(v,q))
for z in labels:
    zz=z; sub=np.eye(len(geom),dtype=complex); toidx=lambda zz:[idx[tuple((np.array(v)+zz)%N)] for v in geom]
    for _ in range(m):
        zp=tuple(np.array(T(zz))%N); sub=Q[np.ix_(toidx(zp),toidx(zz))]@sub;zz=zp
    assert zz==z;tr.append(np.trace(sub))
# Direct evaluation of actual finite-coset integrals of the toy multiplier,
# via its independently assembled chronological matrix-product Fourier polynomial.
cc={}; choices=[(0,0)]+seeds
for path in product(choices,repeat=m):
    mat=np.eye(N*N,dtype=complex);k=np.zeros(2,dtype=int)
    for j,w in enumerate(path):mat=mat@rawk[w];k+=np.array(iterate(T,w,j))
    u=tuple(k); cc[u]=cc.get(u,0)+np.diag(mat)
freq=np.array(list(cc)); diag=np.array(list(cc.values())); labelsnp=np.array(labels);maxerr=0
for h in labels:
    x=(K/P+(Dadj@h)/(N*det))%1
    char=np.exp((2j*np.pi/N)*(labelsnp@h)); weights=np.exp(2j*np.pi*(x@freq.T)).mean(0)
    direct=weights@(diag@char);sector=np.dot(char,tr);maxerr=max(maxerr,abs(direct-sector))
assert maxerr<1e-11
print('toy polynomial moving trace all 49 decks (including dark/nontrivial)',maxerr)
