if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from itertools import product
from collections import defaultdict
from fractions import Fraction as F
from random import Random
import numpy as np
from scipy.linalg import expm
rng=Random(2026122902)
ng=np.random.default_rng(2026122902)
p=41
support=[(a,b) for a,b in product(range(-1,2),range(-9,10)) if (a,b)!=(0,0)]
assert all((a*a-2*b*b)%p for a,b in support)

def sqrt2(n):
    q=p; z=17
    for _ in range(1,n):
        z=next(z+t*q for t in range(p) if ((z+t*q)**2-2)%(q*p)==0);q*=p
    assert (z*z-2)%q==0
    return z

def valuation(x,n):
    r=0
    while r<n and x%p==0:r+=1;x//=p
    return r
# Exact unit split shift lag uniqueness independently in split coordinates.
lag_checks=0
for n in range(1,5):
    N=p**n; T=5*N//p;root=sqrt2(n);lam=(3+2*root)%N
    assert pow(lam,T,N)==1 and pow(lam,T//5,N)!=1
    if n>1: assert pow(lam,T//p,N)!=1
    aa=[(a+root*b)%N for a,b in support]
    assert all(x%p for x in aa)
    orb={}
    cur=1
    for j in range(T):
        assert cur not in orb;orb[cur]=j;cur=cur*lam%N
    assert cur==1
    lag=defaultdict(list)
    for i,a in enumerate(aa):
        for j,b in enumerate(aa):
            target=a*pow(b,-1,N)%N
            if target in orb:
                h=orb[target]; assert pow(lam,h,N)*b%N==a
                lag[(i,j)].append(h)
            lag_checks+=1
    assert all(len(h)==1 for h in lag.values())
# Direct root-count oracle: exhaustive primitive quadratics at small odd primes,
# actual p=41 random and deliberately multiple-root near-singular polynomials.
root_checks=0
for prime in [3,5,41]:
    for m in ([1,2] if prime!=41 else [1,2,3]):
        q=prime**m; xx=np.arange(q,dtype=np.int64)
        polys=list(product(range(q),repeat=3)) if prime!=41 and q<=9 else [tuple(rng.randrange(q) for _ in range(3)) for _ in range(180)]
        polys += [(1,-2*x%q,(x*x-d)%q) for x in range(min(q,11)) for d in [0,1,prime,prime**2%q]]
        for a,b,c in polys:
            if a%prime==b%prime==c%prime==0: continue
            num=int(np.count_nonzero((a*xx*xx+b*xx+c)%q==0))
            assert num<=2*prime**(m//2)
            root_checks+=1
# Exact character linearization with modular multiplicative character phases.
def unit_logs(m):
    q=p**m; phi=(p-1)*p**(m-1)
    g=next(g for g in range(2,100) if g%p and pow(g,phi//2,q)!=1 and pow(g,phi//5,q)!=1 and (m==1 or pow(g,phi//p,q)!=1))
    logs={}; z=1
    for i in range(phi): logs[z]=i; z=z*g%q
    assert len(logs)==phi and z==1
    return logs,phi
logs={m:unit_logs(m) for m in range(1,4)}
lin_checks=stat_checks=0
for n in [2,3]:
    N=p**n
    for r in range(n):
        ell=(n+r+1)//2;K=n-ell
        if K==0: continue
        q=p**K; L1,Phi1=logs[n-r];L2,Phi2=logs[n]
        for _ in range(32):
            a=rng.randrange(1,N);b=rng.randrange(1,N)
            if a%p==0 or b%p==0:continue
            v=rng.randrange(1,p**(ell-r));x0=p**r*v
            if v%p==0 or (x0+a)%p==0: continue
            f1=rng.randrange(Phi1);f2=rng.randrange(Phi2)
            c=F(q*f1*L1[(1+p**(ell-r))%p**(n-r)],Phi1);e=F(q*f2*L2[(1+p**ell)%N],Phi2)
            assert c.denominator==e.denominator==1
            c=int(c)%q;e=int(e)%q
            slope=(b+c*pow(v,-1,q)+e*pow(x0+a,-1,q))%q
            assert (b*p**r*v*v+(b*a+c*p**r+e)*v+c*a)%q==(slope*v*(x0+a))%q
            phases=[]
            for t in range(q):
                x=x0+p**ell*t
                ph=F(f1*(L1[x//p**r]-L1[v]),Phi1)+F(f2*(L2[(x+a)%N]-L2[(x0+a)%N]),Phi2)+F(b*(x-x0),N)
                assert (ph-F(slope*t,q)).denominator==1
                phases.append(np.exp(2j*np.pi*float(ph%1)));lin_checks+=1
            assert abs(sum(phases)-(q if slope==0 else 0))<1e-8
            stat_checks+=1
# Test actual split cycle matrix elements, directly using character eigenstates
# and a sampled unit Weyl shift/frequency, up to 41^3. Includes fixed singleton.
def cycle(n,r,rep):
    N=p**n; l=(3+2*sqrt2(n))%N
    if r==n:return np.array([0],dtype=np.int64)
    T=5*p**(n-r-1); x=p**r*rep%N; arr=[]
    for j in range(T):arr.append(x);x=x*l%N
    assert len(set(arr))==T and x==arr[0]
    return np.array(arr,dtype=np.int64)
entry_checks=0;worst=0.
for n in [1,2,3]:
    N=p**n
    for r in range(n+1):
        for _ in range(16):
            a=rng.choice([z for z in range(1,p) if z%p]); b=rng.choice([z for z in range(1,p) if z%p]);
            c1=cycle(n,r,rng.randrange(1,p));c0=cycle(n,0,rng.randrange(1,p));
            j1=rng.randrange(len(c1));j0=rng.randrange(len(c0))
            idx={int(x):j for j,x in enumerate(c0)}; terms=[]
            for j,x in enumerate(c1):
                y=(int(x)+a)%N
                if y in idx:terms.append(np.exp(2j*np.pi*(F(j1*j,len(c1))-F(j0*idx[y],len(c0))+F(b*int(x),N))))
            mag2=abs(sum(terms))**2/(len(c1)*len(c0)); M=min(p**(-r),p**(-(n-r)/2))
            worst=max(worst,mag2/M); assert mag2<=500*M+1e-12
            entry_checks+=1
# Direct finite depth-restricted gap Fourier masses in actual split N=41 and
# synthetic bounded Hermitian unit Weyl sum (these controls do not replace native A).
N=41; T=5; lam=(3+2*sqrt2(1))%N
cols=[]; ll=[]; rr=[]; seen=set()
for x in range(N):
    if x in seen:continue
    orb=[];y=x
    while y not in orb:orb.append(y);seen.add(y);y=y*lam%N
    assert y==x
    r=0 if x else 1
    for k in range(len(orb)):
        v=np.zeros(N,complex);v[orb]=np.exp(-2j*np.pi*k*np.arange(len(orb))/len(orb))/np.sqrt(len(orb))
        cols.append(v);ll.append(k*T//len(orb));rr.append(r)
W=np.column_stack(cols);ll=np.array(ll);rr=np.array(rr)
assert np.linalg.norm(W.conj().T@W-np.eye(N))<1e-10
perm=np.zeros((N,N),complex);perm[(np.arange(N)*lam)%N,np.arange(N)]=1
assert np.linalg.norm(W.conj().T@perm@W-np.diag(np.exp(2j*np.pi*ll/T)))<1e-10
A=np.zeros((N,N),complex)
for v in [(1,1),(3,7),(8,2),(4,9)]:
    a,b=v; B=np.zeros((N,N),complex); B[(np.arange(N)+a)%N,np.arange(N)]=np.exp(2j*np.pi*b*np.arange(N)/N)
    z=ng.normal()+1j*ng.normal(); A+=z*B+z.conjugate()*B.conj().T
D0=np.diag(np.arange(N)!=0);D1=np.diag(np.arange(N)==0)
assert np.linalg.norm(D1@A@D1)<1e-10
assert np.linalg.norm(A-D0@A@D0-A@D1-D1@A)<1e-10
depthgap_checks=0
for r,D in enumerate([D0,D1]):
    L=A@D; B=W.conj().T@L@W;diff=(ll[:,None]-ll[None,:])%T
    Fd=np.array([np.sum(abs(B[diff==d])**2) for d in range(T)])
    C=[]; ph=np.eye(N,dtype=complex)
    for h in range(T):
        C.append(np.trace(D@A.conj().T@ph@A@ph.conj().T)/N);ph=perm@ph
    assert np.max(abs(Fd-N/T*np.fft.fft(C)))<1e-8
    for d in range(T):assert Fd[d]>=-1e-9;depthgap_checks+=1
# Pole-crossing Schur identity with actual eigenangle collision exactly at pole.
def neg(H):return int(np.sum(np.linalg.eigvalsh((H+H.conj().T)/2)<-1e-8))
def count_window(eig,alpha,beta):
    d=(eig-alpha)%(2*np.pi);return int(np.sum((d>1e-9)&(d<=beta-alpha+1e-9)))
def check_cut(Mtheta,X,cuts):
    N=len(Mtheta); I=np.eye(N);M=np.diag(np.exp(1j*Mtheta))
    U=np.linalg.solve(I-1j*X,(I+1j*X))@M
    eig=np.angle(np.linalg.eigvals(U)); check=0
    for alpha,beta in zip(cuts[:-1],cuts[1:]):
        D0=np.diag(np.tan((alpha-Mtheta)/2));D1=np.diag(np.tan((beta-Mtheta)/2))
        poles=count_window((Mtheta+np.pi)%(2*np.pi),alpha,beta)
        actual=count_window(eig,alpha,beta); bare=count_window(Mtheta,alpha,beta)
        assert actual==neg(D0-X)-neg(D1-X)+poles
        assert bare==neg(D0)-neg(D1)+poles
        assert actual-bare==(neg(D0-X)-neg(D0))-(neg(D1-X)-neg(D1))
        check+=1
    return check
pole_checks=0;null_checks=0
for T in [3,5,7]:
    for _ in range(14):
        labels=np.repeat(np.arange(T),ng.integers(1,4,size=T));N=len(labels);alpha=ng.uniform(-1,1);theta=alpha+2*np.pi*labels/T
        Z=ng.normal(size=(N,N))+1j*ng.normal(size=(N,N));X=(Z+Z.conj().T)/(5*np.sqrt(N))
        eps=.17*2*np.pi/T
        cuts=sorted([alpha+2*np.pi*j/T+s*eps for j in range(T) for s in [-1,1]]+[alpha+2*np.pi-eps])
        pole_checks+=check_cut(theta,X,cuts)
    # Deliberate actual zero(s) at pole of depth labels 0, with arbitrary cross blocks.
    labels=np.repeat(np.arange(T),2);N=len(labels);theta=2*np.pi*labels/T;Q=np.where(labels!=0)[0];P=np.where(labels==0)[0]
    for znull in [1,2,3]:
        X=np.zeros((N,N),complex); dQ=np.tan((np.pi-theta[Q])/2); offsets=np.ones(len(Q))*.63;offsets[:znull]=0
        X[np.ix_(Q,Q)]=np.diag(dQ-offsets)
        cross=ng.normal(size=(len(P),len(Q)))*.1+1j*ng.normal(size=(len(P),len(Q)))*.1
        X[np.ix_(P,Q)]=cross;X[np.ix_(Q,P)]=cross.conj().T
        M=np.diag(np.exp(1j*theta));I=np.eye(N);U=np.linalg.solve(I-1j*X,(I+1j*X))@M
        assert np.sum(np.linalg.svd(-I-U,compute_uv=False)<1e-9)==znull
        assert neg(np.diag(np.tan((np.pi-.01-theta)/2))-X)-neg(np.diag(np.tan((np.pi+.01-theta)/2))-X)==znull-len(P)
        pole_checks+=check_cut(theta,X,[np.pi-.01,np.pi+.01]);null_checks+=1
# Exact nonnegative cut moment and exponent controls.
moment_checks=0
for T in [5,9,13]:
    for _ in range(20):
        g=[rng.randrange(8) for _ in range(T)]; m=[[rng.randrange(6) for _ in range(T)] for _ in range(T)]
        Q=[sum(m[l][r]*g[(j-l)%T]*g[(j-r)%T] for l in range(T) for r in range(T)) for j in range(T)]
        M=max(map(max,m));Fmax=max(sum(m[l][(l-d)%T] for l in range(T)) for d in range(T));GS=sum(g)**2
        assert max(Q)<=M*GS;assert sum(Q)<=Fmax*GS
        for k in range(2,10):
            assert sum(q**k for q in Q)<=(M*GS)**(k-1)*Fmax*GS
            moment_checks+=1
for n in range(1,71):
    for k in range(2,15):
        for r in range(n+1):
            base=max(F(r),F(n-r,2))*(1-F(1,k))+F(r,k)
            if k==2:assert base>=F(n,4)
            if k>=3:assert base>=F(n,3)
            moment_checks+=1
print(f'PASS: {lag_checks} exact unit split-lag pairs; {root_checks} primitive quadratic root controls; {lin_checks} exact character linearization phases, {stat_checks} stationary inner sums; {entry_checks} direct cycle matrix entries (max normalized {worst:.3g}); {depthgap_checks} restricted gap Fourier masses; {pole_checks} pole-inclusive inertia count windows, {null_checks} deliberate actual-at-pole nullities; {moment_checks} exact nonnegative moment/exponent controls.')
print('Finite arithmetic/numerical controls only; no full asymptotic or fixed-coupling claim.')
