if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from fractions import Fraction as F
from collections import defaultdict
from itertools import product
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(20261228)
S=((3,4),(2,3));ID=((1,0),(0,1))
def mm(A,B,N):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%N for j in range(2)) for i in range(2))
def mp(A,m,N):
    C=ID
    while m:
        if m&1:C=mm(C,A,N)
        A=mm(A,A,N);m//=2
    return C
def mv(A,v,N):return tuple(sum(A[i][k]*v[k] for k in range(2))%N for i in range(2))
# Superset of the actual literal support, including all primitive nonzero allowed modes.
support=[(a,b) for a,b in product(range(-1,2),range(-9,10)) if (a,b)!=(0,0)]
orbit_checks=0
for n in range(1,9):
    N=41**n; T=5*N//41
    assert mp(S,T,N)==ID
    for v in support:
        p=tuple(x%N for x in v)
        assert mv(mp(S,T,N),v,N)==p
        assert mv(mp(S,T//5,N),v,N)!=p
        if n>1:assert mv(mp(S,T//41,N),v,N)!=p
        orbit_checks+=1
# Exact integer-frequency arithmetic, no floating point phases: weighted
# coefficient sums and telescoping H(A−A_H)=H(B_H−Q B_H).
cob=0
for n in (1,2,3):
    N=41**n;T=5*N//41
    coeff={tuple(x%N for x in v):((i%5)-2 or 3) for i,v in enumerate(support)}
    sumc=sum(c*c for c in coeff.values()); cap=len(coeff)
    for H in sorted(set([1,2,min(5,T),min(33,T),max(1,T//3),T])):
        AH=defaultdict(int);BH=defaultdict(int);cur=coeff.copy()
        for j in range(H):
            for v,c in cur.items():
                AH[v]+=c;BH[v]+=(H-1-j)*c
            cur={mv(S,v,N):c for v,c in cur.items()}
        QB={mv(S,v,N):c for v,c in BH.items()}
        keys=set(AH)|set(BH)|set(QB)|set(coeff)
        assert all(H*coeff.get(v,0)==AH.get(v,0)+BH.get(v,0)-QB.get(v,0) for v in keys)
        assert sum(c*c for c in AH.values())<=cap*H*sumc
        assert sum(c*c for c in BH.values())<=cap*sumc*sum(j*j for j in range(H))
        cob+=1

# Small actual finite native matrices; check exact-form Duhamel bounds numerically.
def native(n):
    A=np.zeros((n,n),complex);M=np.zeros((n,n),complex);i8=pow(8,-1,n)
    def rel(t):return (1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
    for x in range(n):
        t=x/n
        A[x,x]+=np.cos(14*np.pi*t)+rel(t)/10+rel(t)*np.sin(2*np.pi*t)/100-0.1
        off=(-3-4j)*.001*rel(t+.5+1/(2*n))
        A[x,(x+1)%n]+=off;A[(x+1)%n,x]+=off.conjugate()
        for y in range(n):M[x,y]=np.exp(2j*np.pi*((-i8*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
    return A,M
def norm2(A,n):return np.linalg.norm(A,'fro')/np.sqrt(n)
def com(A,B):return A@B-B@A
def angles(X,cut):return np.sort((np.angle(np.linalg.eigvals(X))-cut)%(2*np.pi))
matchecks=matchchecks=0
for n in (3,5,9,41):
    A,M=native(n)
    for H in (1,3,5):
        a=A.copy();AH=np.zeros_like(A);BH=np.zeros_like(A)
        for j in range(H):
            AH+=a/H;BH+=(H-1-j)*a/H;a=M@a@M.conj().T
        QB=M@BH@M.conj().T
        assert np.linalg.norm(A-AH-BH+QB)<1e-10
        X=-BH;Y=A;Z=QB
        for dt in (0.001,-0.05,0.5):
            UP=expm(1j*dt*X)@expm(1j*dt*Y)@expm(1j*dt*Z)@M
            R=expm(1j*dt*AH)@M
            err=UP-R
            bound=dt**2/2*(np.linalg.norm(com(X,Y),2)+np.linalg.norm(com(X+Y,Z),2))
            bound2=dt**2/2*(norm2(com(X,Y),n)+norm2(com(X+Y,Z),n))
            assert np.linalg.norm(err,2)<=bound+1e-10 and norm2(err,n)<=bound2+1e-10
            matchecks+=1
            if dt==0.001:
                aa=np.sort(np.angle(np.linalg.eigvals(M))%(2*np.pi));gap=(np.roll(aa,-1)-aa)%(2*np.pi);j=np.argmax(gap)
                cut=(aa[j]+gap[j]/2)%(2*np.pi)
                dx=angles(UP,cut)-angles(M,cut)
                assert np.max(abs(dx))<=abs(dt)*np.linalg.norm(AH,2)+np.pi/2*np.linalg.norm(err,2)+1e-9
                assert np.sqrt(np.mean(dx*dx))<=abs(dt)*norm2(AH,n)+np.pi/2*norm2(err,n)+1e-9
                matchchecks+=1

def multiplicities(n):
    N=41**n;T=5*N//41;r=np.zeros(T,dtype=int)
    for s in range(1,n+1):r[::T//(5*41**(s-1))]+=8
    r[0]+=1
    assert r.sum()==N and sum(int(x)**3 for x in r)<=100*N
    return r
def w(t):return 16*max(F(0),1-4*abs(t-F(3,2)))**2
def bare_grouped(n):
    N=41**n
    z=sum(w(F(5*l,41)) for l in range(1,16))
    for k in range(1,n):
        z+=F(1,41**(2*k))*sum(w(F(5*l,41**(k+1))) for l in range(1,41**(k+1)*2//5+1) if l%41)
    z+=sum(w(F(m,N)) for m in range(5*N//4,7*N//4+1) if m%5)/N**2
    return z
def bare_direct(n):
    N=41**n;z=F(0)
    for m in range(5*N//4,7*N//4+1):
        r=0
        if m%5==0:
            s=m//5;r=1
            while s%41==0:r+=1;s//=41
            r=min(r,n)
        z+=w(F(m,N))*41**(2*r)/N**2
    return z
barechecks=0
for n in (1,2,3):
    multiplicities(n)
    assert bare_grouped(n)==bare_direct(n)
    assert bare_grouped(n)>F(8,3)
    barechecks+=1

# Finite exact-shaped kernel comparison, direct real pair sums on N=41.
N=41; r=multiplicities(1);T=len(r);labels=np.repeat(np.arange(T),r);theta=2*np.pi*labels/T
ms=np.arange(5*N//4,7*N//4+1);ww=np.array([float(w(F(int(m),N))) for m in ms])
def kernel(x):
    return sum(a*np.cos(m*x) for m,a in zip(ms,ww))
base=kernel(theta[:,None]-theta[None,:])/N**2
pairchecks=0
for _ in range(80):
    eps=rng.normal(size=N)*rng.uniform(.01,2)
    if _%2:eps[rng.choice(N,3,replace=False)]*=9
    a=max(abs(eps)); e=np.sqrt(np.mean(eps**2));R=max(1,((1+a)*e*np.log(N))**(1/3))
    bad=abs(eps)>R;good=~bad;M=bad.sum()
    assert M*R*R<=N*e*e+1e-10
    ang=theta+eps/N;new=kernel(ang[:,None]-ang[None,:])/N**2
    # Compare exact pair difference in each sector with explicit analytic
    # envelope constants (intentionally nonoptimal).
    dist=np.minimum(abs(labels[:,None]-labels[None,:]),T-abs(labels[:,None]-labels[None,:]))
    hR=1/(1+np.maximum(2*np.pi*N/T*dist-2*R,0)**2)
    ha=1/(1+np.maximum(2*np.pi*N/T*dist-2*a,0)**2)
    gg=good[:,None]&good[None,:];bb=bad[:,None]&bad[None,:]
    assert np.sum(abs((new-base)[gg]))<=5000*np.sum(((abs(eps[:,None])+abs(eps[None,:]))/N*hR)[gg])+1e-8
    assert np.sum(abs(new[bb])+abs(base[bb]))<=6000/N*np.sum(ha[bb])+1e-8
    # Independent direct RHS of the good/bad global estimate; no fixed-t claim.
    E=e+e**(4/3)*((1+a)*np.log(N))**(1/3)+e*e*np.log(N)
    assert abs(np.sum(new-base))<=1e5*E+1e-8
    pairchecks+=1
print('exact primitive orbit length checks / exact weighted coboundary bounds:',orbit_checks,cob)
print('direct small native Duhamel op+HS / joint matched eigenangle comparisons:',matchecks,matchchecks)
print('exact rational bare grouped scalar / direct good-bad pair kernel checks:',barechecks,pairchecks)
print('PASS: polynomial vanishing-coupling analytic bound constituent checks only, no fixed literal tau conclusion.')
