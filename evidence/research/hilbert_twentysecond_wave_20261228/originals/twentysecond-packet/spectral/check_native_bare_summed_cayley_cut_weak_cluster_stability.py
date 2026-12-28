if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from itertools import product
from collections import defaultdict
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm,schur
rng=np.random.default_rng(2026122901)
S=((3,4),(2,3))
support=[v for v in product(range(-1,2),range(-9,10)) if v!=(0,0)]
# Exact modular orbit-lag support for a superset of the actual finite native labels.
lag_checks=0
for n in [1,2,3]:
    N=41**n; T=5*N//41
    target={tuple(z%N for z in v) for v in support}
    for v in target:
        v0=v; hits=defaultdict(list)
        for h in range(T):
            if v in target: hits[v].append(h)
            v=tuple(sum(S[i][j]*v[j] for j in range(2))%N for i in range(2))
        assert v==v0
        assert all(len(L)==1 for L in hits.values())
        lag_checks+=len(target)

def neg(H,tol=1e-8): return int(np.sum(np.linalg.eigvalsh((H+H.conj().T)/2)<-tol))
def flat(T,labels,A):
    N=len(labels); dif=(labels[:,None]-labels[None,:])%T
    Fd=np.array([np.sum(abs(A[dif==d])**2) for d in range(T)])
    C=np.fft.ifft(Fd)*T/N
    for h in range(T):
        phase=np.exp(2j*np.pi*h*labels/T)
        assert abs(C[h]-np.trace(A.conj().T@(phase[:,None]*A*phase.conj()[None,:]))/N)<1e-9
    assert np.max(abs(Fd-N/T*np.fft.fft(C)))<1e-8
    return Fd

def controls(A,labels,T,alpha,delta,eps):
    N=len(labels);theta=alpha+2*np.pi*labels/T;M=np.diag(np.exp(1j*theta));I=np.eye(N)
    t,W=np.linalg.eigh(A); X=(W*np.tan(delta*t/2))@W.conj().T
    U=expm(1j*delta*A)@M
    eigangles=np.angle(np.linalg.eigvals(U))
    Fd=flat(T,labels,A)
    total=0; total_bound=0; count_error=0; max_cayley=0
    for sign in [-1,1]:
        g=abs(1/np.tan(np.pi*(np.arange(T)/T+sign*eps/N)))
        cyc=np.array([np.sum(g*np.roll(g,d)) for d in range(T)])
        assert abs(np.sum(cyc)-np.sum(g)**2)<1e-7*max(1,np.sum(cyc))
        Wd=0; Xd=0; Ed=0; sign_count=0;counts=[]
        E=X-delta*A/2
        for j in range(T):
            angle=alpha+2*np.pi*(j/T+sign*eps/N)
            z=np.exp(1j*angle); d=np.tan((angle-theta)/2)
            D=np.diag(d); R=1/np.sqrt(abs(d)); B=R[:,None]*X*R[None,:]
            L=(I-1j*X)@(z*I-U)@np.diag(1/(z+np.diag(M)))
            err=np.linalg.norm(L-1j*(D-X),'fro'); max_cayley=max(max_cayley,err)
            assert err<1e-7
            mismatch=abs(neg(D-X)-neg(D)); sign_count+=mismatch
            assert mismatch<=np.sum(abs(np.linalg.eigvalsh(B))>=1-1e-8)
            assert mismatch<=np.linalg.norm(B,'fro')**2+1e-7
            Wd+=np.linalg.norm(R[:,None]*A*R[None,:],'fro')**2
            Xd+=np.linalg.norm(B,'fro')**2
            Ed+=np.linalg.norm(R[:,None]*E*R[None,:],'fro')**2
            counts.append(neg(D-X))
        assert abs(Wd-np.dot(Fd,cyc))<1e-7*max(1,Wd)
        assert Wd<=max(Fd)*sum(g)**2+1e-7*max(1,Wd)
        assert Ed<=np.linalg.norm(E,'fro')**2*sum(g*g)+1e-7*max(1,Ed)
        assert Xd<=delta**2/2*Wd+2*Ed+1e-7*max(1,Xd)
        assert sign_count<=Xd+1e-7
        total+=sign_count;total_bound+=Xd
        if sign==-1: left=counts
        else: right=counts
    for j in range(T):
        diff=(eigangles-(alpha+2*np.pi*j/T)+np.pi)%(2*np.pi)-np.pi
        c=np.count_nonzero((diff>-2*np.pi*eps/N)&(diff<=2*np.pi*eps/N))
        r=np.count_nonzero(labels==j)
        assert c==left[j]-right[j]
        count_error+=abs(c-r)
    assert count_error<=total<=total_bound+1e-7
    return 2*T,count_error,max_cayley

# Actual native N=41 score and metaplectic matrix, in a numerically orthonormal bare basis.
N=41;T=5
A=np.zeros((N,N),complex);M=np.zeros((N,N),complex);i8=pow(8,-1,N)
def rel(t): return (1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
for x in range(N):
    t=x/N
    A[x,x]+=np.cos(14*np.pi*t)+rel(t)/10+rel(t)*np.sin(2*np.pi*t)/100-0.1
    off=(-3-4j)*.001*rel(t+.5+1/(2*N))
    A[x,(x+1)%N]+=off; A[(x+1)%N,x]+=off.conjugate()
    for y in range(N):M[x,y]=np.exp(2j*np.pi*((-i8*(3*x*x-2*x*y+3*y*y))%N)/N)/np.sqrt(N)
BM,W=schur(M,output='complex'); alpha=np.angle(BM[0,0]**T)/T
labels=np.rint((np.angle(np.diag(BM))-alpha)*T/(2*np.pi)).astype(int)%T
assert np.linalg.norm(BM-np.diag(np.exp(1j*(alpha+2*np.pi*labels/T))))<1e-10
AB=W.conj().T@A@W
checks=mismatches=0; maxerr=0
for delta in [.001,.03,-.08,.22,-.6,.9]:
    for eps in [.06,.21,.9]:
        c,m,e=controls(AB,labels,T,alpha,delta,eps);checks+=c;mismatches+=m;maxerr=max(maxerr,e)
# Random odd-grid controls including unequal ranks, arbitrary common phase and strong movement.
for _ in range(30):
    T=int(rng.choice([3,5,7,9])); labels=np.repeat(np.arange(T),rng.integers(1,5,size=T));N=len(labels)
    Z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));A=(Z+Z.conj().T)/(5*np.sqrt(N))
    alpha=rng.uniform(-np.pi,np.pi);delta=rng.uniform(-1.3,1.3);eps=rng.uniform(.03,N/T/8)
    c,m,e=controls(A,labels,T,alpha,delta,eps);checks+=c;mismatches+=m;maxerr=max(maxerr,e)
assert mismatches>0
# Exact rational half-open scalar cut logic, with deliberate zero endpoints:
endpoints=0
for l,r,x in product(range(-4,5),repeat=3):
    if l<r:
        assert int(l-x<0)-int(r-x<0)==int(l<x<=r)
        endpoints+=1
# Exact cleared scale and parameter arithmetic, no asymptotic numerical inference.
scale=0
for N in [41,41**2,41**3]:
    for u in [F(1,100),F(2),F(13),F(-2)]:
        delta=u/N
        assert delta**2*N**2==u**2
        assert delta**6*N**3==u**6/N**3
        assert delta**6*N**2==u**6/N**4
        scale+=1
print(f'PASS: {lag_checks} exact native-support lag uniqueness checks; {checks} finite Cayley-cut/congruence/weighted-bin controls incl actual N=41; {mismatches} total observed cut-neighborhood count defects; {endpoints} exact half-open scalar endpoints; {scale} scale identities; max Cayley residual {maxerr:.3g}.')
print('Finite tests only, independent weak-law analytic theorem; no moment or literal fixed-coupling claim.')
