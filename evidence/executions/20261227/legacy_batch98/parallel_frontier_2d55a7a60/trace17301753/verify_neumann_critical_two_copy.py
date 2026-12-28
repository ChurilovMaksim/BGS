#!/usr/bin/env python3
"""Exact native rate, maximizer and normalizations for the critical operator
profile. Smaller explicit finite matrix fixtures test structural identities,
not the asymptotic physical channel."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from collections import Counter
import math
from itertools import product
import numpy as np
p=41
def R(k):return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(k),0)
g={}
for a in range(-9,10):
    for b in (-1,0,1):
        z = (2000*(abs(a)==7)+100*R(a)-400*(a==0),5*(R(a+1)-R(a-1))) \
           if b==0 else (-3*(-1)**(a%2)*R(a),-4*b*(-1)**(a%2)*R(a))
        if z!=(0,0):g[a,b]=z
assert len(g)==32
def T(v):a,b=v;return 3*a+2*b,4*a+3*b
def mod(v):return tuple(x%p for x in v)
hh={v:x*x+y*y for v,(x,y) in g.items()}
for v,z in g.items():
    if T(v) in g:
        w=T(v);x,y=g[w]; hh[w]+=2*(x*z[0]+y*z[1])
    v2=T(T(v))
    assert abs(v2[1])>=7 and v2[0]*v2[1]>0
    assert (v[0]+v[1]*pow(17,-1,41))%41 and (v[0]-v[1]*pow(17,-1,41))%41
assert sum(hh.values())==6603188
assert all(c>0 and hh[tuple(-x for x in v)]==c for v,c in hh.items())
assert hh[1,1]==hh[-1,-1]==44
assert Q(sum(hh.values()),4000**2)==Q(1650797,4000000)
rotated=Counter()
for v,h in hh.items():
    for _ in range(5):rotated[mod(v)]+=h;v=T(v)
S=sum(rotated.values());assert S==33015940

lo=Q(3141592653589793,10**15);hi=Q(3141592653589794,10**15)
def at_inv(d,n):return sum(Q((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(n))
assert lo<16*at_inv(5,16)-4*at_inv(239,17)<16*at_inv(5,17)-4*at_inv(239,16)<hi
def cosbound(k,M,upper):
    a=2*min(k%p,-k%p)/Q(p)
    return sum((-1)**i*(a*(hi if (i%2==0)==upper else lo))**(2*i)/math.factorial(2*i) for i in range(M+1))
LB=[cosbound(k,7,False) for k in range(21)]
UB=[cosbound(k,8,True) for k in range(21)]
def hist(a):
    x,y=a;H=Counter()
    for (v,w),h in rotated.items():
        d=(v*y-w*x)%p;H[min(d,p-d)]+=h
    return H
def bound(a,L):
    return sum(h*L[d] for d,h in hist(a).items())/S
a=(19,0);best=set()
for _ in range(5):best.add(mod(a));best.add(mod(tuple(-x for x in a)));a=T(a)
assert len(best)==10
buckets={k:hist(k) for k in product(range(p),repeat=2) if k!=(0,0)}
topHist=buckets[19,0]
assert all(buckets[a]==topHist for a in best)
literal={0:6601788,1:13000800,4:200,5:203600,6:13121800,7:40400,
         9:100,10:976,11:41000,12:400,13:100,15:400,16:1800,
         17:400,18:100,19:1976,20:100}
assert dict(topHist)==literal
rL,rU=bound((19,0),LB),bound((19,0),UB)
assert Q(8348,10000)<rL<rU<Q(8349,10000)
runner=max(bound(a,UB) for a in buckets if a not in best)
assert runner<Q(786,1000)<rL
sigma=Q(1650797,4000000)
laL,laU=sigma*(1-rU),sigma*(1-rL)
assert Q(68171,10**6)<laL<laU<Q(68172,10**6)
print("All 1680 weighted real means:", "rho* interval", float(rL),float(rU),
       "runner upper",float(runner),"lambda* interval",float(laL),float(laU),
       "max orbit",sorted(best))

# Small fibre Lie square identity: each full-weight actual same-side family
# is included; both crossed charts independently diagonalize their pairs;
# embedded one-body equality is exact.  This is a structural test only.
rng=np.random.default_rng(413419)
for N in (3,5):
    omega=np.exp(2j*np.pi/N); W={}
    for v in product(range(N),repeat=2):
        a,b=v;wv=np.zeros((N,N),complex)
        for k in range(N):wv[(k+a)%N,k]=omega**((b*(k+a*pow(2,-1,N)))%N)
        W[v]=wv
    I=np.eye(N);D0=N*N
    identity=np.eye(D0)
    swap=np.eye(D0).reshape(N,N,N,N).transpose(1,0,2,3).reshape(D0,D0)
    sw=swap-np.vdot(identity,swap)/np.vdot(identity,identity)*identity
    sw/=np.linalg.norm(sw); eye=identity/N
    inv=np.column_stack([eye.flatten(order='F'),sw.flatten(order='F')])
    proj=inv@inv.conj().T
    H=np.zeros((D0**2,D0**2),complex)
    H1=np.zeros((N*N,N*N),complex)
    total=0.
    cols=[]
    for i in range(N*N):
        v=np.zeros(N*N);v[i]=1;yy=v.reshape(N,N,order='F')
        cols.append(np.kron(yy,I).flatten(order='F')/math.sqrt(N))
    emb=np.column_stack(cols)
    # Complete weighted seed finite operator; modular dimensions are unrelated
    # to the physical p41 split and do NOT test its limit.
    for a,h in rotated.items():
        v=mod(a);v=tuple(t%N for t in a);w=float(Q(h,S));total+=w
        z=W[v];J=np.kron(z,I)+np.kron(I,z)
        C=np.kron(np.eye(D0),J)-np.kron(J.T,np.eye(D0))
        C1=np.kron(I,z)-np.kron(z.T,I)
        H+=w*(C.conj().T@C)
        H1+=w*(C1.conj().T@C1)
    assert abs(total-1)<1e-12
    assert np.linalg.norm(H@proj)<1e-10
    assert np.linalg.norm(H@emb-emb@H1)<1e-10
    vals=np.linalg.eigvalsh(H)
    assert vals[0]>-1e-10
    for v,z in W.items():
        r=sum(float(Q(h,S))*np.cos(2*np.pi*(a[0]*v[1]-a[1]*v[0])/N)
              for a,h in rotated.items())
        e=2*(1-r)
        f=z.flatten(order='F')/math.sqrt(N)
        assert np.linalg.norm(H1@f-e*f)<1e-9
    # Unit right factor removes no singular values on Haar complement.
    U=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));q,r=np.linalg.qr(U)
    q=q@np.diag(np.exp(-1j*np.angle(np.diag(r))))
    qq=np.kron(q,q);D=np.kron(qq.conj(),qq)
    w,V=np.linalg.eigh(H);expH=(V*np.exp(-.45*w))@V.conj().T
    e1=expH@D-proj; e2=expH-proj
    assert abs(np.linalg.norm(e1,ord=2)-np.linalg.norm(e2,ord=2))<1e-9
    print("Actual small-matrix weighted generator and Haar restriction:",N,
          "embedding residual",np.linalg.norm(H@emb-emb@H1))
print("All critical profile checks passed.")

