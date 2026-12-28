#!/usr/bin/env python3
"""Independent exact path sweep and finite numerical full-gibbs transport guards."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
import random, math
from itertools import product
import numpy as np
from scipy.linalg import expm
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
rng=random.Random(4131584)
def wrap(x,N):return x%N
def split_arc(lo,hi,N):
 if hi-lo>=N:return [(F(0),F(N))]
 a=lo%N;b=a+(hi-lo)
 return [(a,b)]if b<=N else [(a,F(N)),(F(0),b-N)]
def union_len(intervals):
 S=sorted(intervals)
 if not S:return F(0)
 lo,hi=S[0];ans=F(0)
 for a,b in S[1:]:
    if a>hi:ans+=hi-lo;lo,hi=a,b
    else:hi=max(hi,b)
 return ans+hi-lo
checks=0
for N in (5,9,13,21):
 for _ in range(160):
    A=F(rng.randint(1,N-2),4); d=F(rng.randint(1,8),20)
    if 2*A+2*d>=N:continue
    arcs=[];W=F(0)
    for i in range(N):
        x=F(rng.randrange(0,20*N),20)
        delta=F(rng.randrange(-10*N,10*N+1),20)
        # actual shortest arc, may cross coordinate seam.
        lo=min(x,x+delta);hi=max(x,x+delta)
        assert abs(delta)<=F(N,2)
        W+=abs(delta)/N
        for boundary in (-A,A):arcs+=split_arc(lo-boundary-d,hi-boundary+d,N)
    p=union_len(arcs)/N
    assert p<=2*W+4*d
    checks+=1
print('Exact circular seam/path sweep:',checks,'rational union-measure checks.')

rg=np.random.default_rng(4131555)
def circ_dist(x,y,N):return np.abs((np.array(x)-np.array(y)+N/2)%N-N/2)
def distI(x,A,N):return np.maximum(circ_dist(x,0,N)-A,0)
def log_chord(y,u,N):return np.log(2*np.abs(np.sin(np.pi*(np.array(u)-np.array(y))/N)))
def LL(y,u,N):return log_chord(y,u,N)-log_chord(0,u,N)
guard=0;worst=0
for N in (7,11,19,41):
 for _ in range(500):
    A=1.1;u=rg.uniform(-2*N,2*N);y=rg.uniform(-A,A);D=distI(u,A,N)
    if D<.1:continue
    derivative=(np.pi/N)*(1/np.tan(np.pi*(u-y)/N)-1/np.tan(np.pi*u/N))
    bound=np.pi**2*A/(4*D**2)
    assert abs(derivative)<=bound+1e-10
    fd=(LL(y,u+1e-6,N)-LL(y,u-1e-6,N))/2e-6
    worst=max(worst,abs(fd-derivative));guard+=1
assert worst<1e-6
print('Exterior log-chord difference derivative:',guard,'seam-inclusive guards;',worst,'max finite difference discrepancy.')
# finite quadrature full exterior (no omitted labels); good coupled origin.
checks=0
for N in (7,11,13):
 for rep in range(40):
    A=1.0;d=.15;n=1+rep%3;beta=(.5,1,2)[rep%3]
    ext=rg.uniform(A+2*d,N-A-2*d,size=N-n)
    # allow short seam extended shifts but remain outside by construction
    delt=rg.uniform(-d,d,size=N-n);ext2=ext+delt
    Z=np.pi**2*A/4*sum(abs(w)/min(distI(u,A,N),distI(v,A,N))**2 for u,v,w in zip(ext,ext2,delt))
    ys=np.linspace(-A,A,15)
    G=np.array(list(product(ys,repeat=n)))
    # remove collision rows where both exact true densities vanish.
    ix=np.ones(len(G),bool)
    for i in range(n):
     for j in range(i):ix &= (G[:,i]!=G[:,j])
    G=G[ix]
    base=np.zeros(len(G))
    for i in range(n):
     for j in range(i):base+=log_chord(G[:,i],G[:,j],N)
    h1=base.copy();h2=base.copy()
    for u,v in zip(ext,ext2):
     for i in range(n):h1+=LL(G[:,i],u,N);h2+=LL(G[:,i],v,N)
    assert np.max(np.abs(h1-h2))<=n*Z+1e-10
    p=np.exp(beta*h1-np.max(beta*h1));p/=p.sum();q=np.exp(beta*h2-np.max(beta*h2));q/=q.sum()
    assert np.max(np.abs(np.log(p/q)))<=2*beta*n*Z+1e-10
    obs=np.exp(-np.sum(np.exp(-G**2),axis=1))
    assert abs(p@obs-q@obs)<=min(2,np.expm1(2*beta*n*Z))+1e-10
    checks+=1
print('Full exterior Gibbs finite quadrature:',checks,'collision-excluded exact common-factor ratio guards.')
# noncommuting unitary eigenangle matching by bottleneck feasibility, including repeated clusters.
checks=0
for N in (2,4,8,16):
 for it in range(40):
    ang=rg.uniform(-np.pi,np.pi,size=N)
    if it%3==0:ang[:N//2]=np.pi-.01
    U=np.diag(np.exp(1j*ang))
    A=rg.normal(size=(N,N))+1j*rg.normal(size=(N,N));H=(A+A.conj().T)/2
    H*=rg.uniform(.001,.7)/np.linalg.norm(H,2)
    V=U@expm(1j*H)
    delta=np.linalg.norm(U-V,2);bound=2*np.arcsin(min(1,delta/2))
    ua=np.angle(np.linalg.eigvals(U));va=np.angle(np.linalg.eigvals(V))
    E=(circ_dist(ua[:,None],va[None,:],2*np.pi)<=bound+2e-10)
    match=maximum_bipartite_matching(csr_matrix(E),perm_type='row')
    assert min(match)>=0
    checks+=1
print('Unitary spectral bottleneck matching:',checks,'noncommuting/repeated-cluster numerical guards.')
print('PASS independent circular Gibbs transport controls.')
