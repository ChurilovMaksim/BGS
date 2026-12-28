if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from fractions import Fraction as F
import numpy as np
rng=np.random.default_rng(20261228)

def rank(A,tol=1e-8):
    return int(np.sum(np.linalg.svd(A,compute_uv=False)>tol))

def cayley(H):
    n=len(H);I=np.eye(n)
    return (H-1j*I)@np.linalg.inv(H+1j*I)

def arc_checks(A,B,r):
    # All endpoint midpoints of finite angle lists on circle; wrap included.
    aa=np.sort(np.angle(np.linalg.eigvals(A))%(2*np.pi));bb=np.sort(np.angle(np.linalg.eigvals(B))%(2*np.pi))
    pts=np.sort(np.r_[aa,bb]);gaps=(np.roll(pts,-1)-pts)%(2*np.pi)
    mid=((pts+gaps/2)%(2*np.pi))[gaps>1e-7]
    n=0
    for u in mid:
        xa=(aa-u)%(2*np.pi);xb=(bb-u)%(2*np.pi)
        for v in mid:
            if u==v:continue
            ell=(v-u)%(2*np.pi)
            assert abs(np.sum(xa<ell)-np.sum(xb<ell))<=r
            n+=1
    return n

# Random Hermitian low-rank perturbations, exact inertia p+q and numerical
# circular count replay. A deterministic diagonal example attains rank bound
# with both positive and negative inertia (two boundary crossings).
count=0;sharp=0
for n in (4,7,10):
    for p,q in ((1,0),(0,1),(1,1),(2,1)):
        for _ in range(5):
            H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+H.conj().T)/2
            V,_=np.linalg.qr(rng.normal(size=(n,p+q))+1j*rng.normal(size=(n,p+q)))
            D=V@np.diag([1.7]*p+[-1.4]*q)@V.conj().T
            A,B=cayley(H),cayley(H+D)
            assert rank(A-B)==p+q
            count+=arc_checks(A,B,p+q)
a=np.array([-2.,2.,4.,5.]); b=np.array([0.,0.4,4.,5.])
e=b-a; assert np.sum(e>0)==1 and np.sum(e<0)==1
assert np.sum(abs(b)<1)-np.sum(abs(a)<1)==2
A=cayley(np.diag(a));B=cayley(np.diag(b));assert rank(A-B)==2
count+=arc_checks(A,B,2);sharp+=1

# Exact actual split combinatorics: grouped count vs literal multiset at
# smaller tower levels, asymptotic formula rational throughout.
def q0_grouped(n):
    T=5*41**(n-1);prev=0;total=0
    for s in range(1,n+1):
        curr=5*41**(s-1);total+=(curr-prev)*(8*(n-s+1))**2;prev=curr
    return total+16*n # +16n+1 from adding fixed position, minus scalar 1
qchecks=0
for n in range(1,11):
    N=41**n; actual=q0_grouped(n)
    assert F(actual)==F(42,5)*(N-1)
    if n<=3:
        T=5*41**(n-1);rr=np.zeros(T,dtype=np.int64)
        for s in range(1,n+1):
            rr[::T//(5*41**(s-1))]+=8
        rr[0]+=1
        assert int(rr.sum())==N and int(rr@rr)-1==actual
        for k in (0,1,2,T//2,T-1):
            assert int(rr@np.roll(rr,k))<=actual+1
    qchecks+=1

def w(t):
    return 16*max(F(0),1-4*abs(t-F(3,2)))**2
dv=0
for N in list(range(3,180))+[41,1681,68921]:
    W=[w(F(m,N)) for m in range(2*N+2)]
    diff=sum(abs(W[j+1]-2*W[j]+W[j-1]) for j in range(1,len(W)-1))
    assert diff<=F(512,N)
    dv+=1
bare=F(72,5)-F(33280,5043)
assert bare>F(77,10)

# Direct small native generator-basis Schur factorization, numerical
# (not a literal tau scale computation). Actual finite A and M, bare and
# one illustrative real t, verify rank and stationary multiplicity.
def native(n):
    G=np.zeros((n,n),complex);M=np.zeros((n,n),complex);i8=pow(8,-1,n)
    def rel(t):return (1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
    for x in range(n):
        t=x/n
        G[x,x]+=np.cos(14*np.pi*t)+rel(t)/10+rel(t)*np.sin(2*np.pi*t)/100-0.1
        off=(-3-4j)*.001*rel(t+.5+1/(2*n))
        G[x,(x+1)%n]+=off;G[(x+1)%n,x]+=off.conjugate()
        for y in range(n):M[x,y]=np.exp(2j*np.pi*((-i8*(3*x*x-2*x*y+3*y*y))%n)/n)/np.sqrt(n)
    a,V=np.linalg.eigh(G);M=V.conj().T@M@V
    assert np.linalg.norm(M.conj().T@M-np.eye(n))<1e-12
    ext=[i*n+j for i in range(n) for j in range(n) if i!=j]
    E=np.zeros((n*n,n-1),complex)
    for k in range(1,n):
        E[np.arange(k)*(n+1),k-1]=1/np.sqrt(k*(k+1));E[k*(n+1),k-1]=-k/np.sqrt(k*(k+1))
    P=np.column_stack([E,np.eye(n*n)[:,ext]])
    def compressed(X):
        return P.conj().T@np.kron(X,X.conj())@P
    def schur(Q):
        d=n-1;A=Q[:d,:d];B=Q[:d,d:];C=Q[d:,:d];D=Q[d:,d:]
        assert np.linalg.norm(A,2)<1-1e-8
        S=D+C@np.linalg.solve(np.eye(d)-A,B)
        assert np.linalg.norm(S.conj().T@S-np.eye(len(S)))<1e-10
        W=np.zeros_like(Q);W[:d,:d]=np.eye(d);W[d:,d:]=S
        assert rank(Q-W)<=d
        assert len(Q)-rank(Q-np.eye(len(Q)))==len(S)-rank(S-np.eye(len(S)))
        return S,W
    Q=compressed(M);S,W=schur(Q);d=n-1
    checks=arc_checks(Q,W,d)
    t=.13/n
    U=np.diag(np.exp(1j*t*n*a))@M
    St,Wt=schur(compressed(U))
    omega=np.array([np.exp(1j*t*n*(a[i//n]-a[i%n])) for i in ext])
    assert np.max(abs(St-omega[:,None]*S))<1e-10
    return checks
native_checks=sum(native(n) for n in (3,5,9))

print('random mixed-inertia arc checks / sharp diagonal examples:',count,sharp)
print('exact grouped bare multiplicity tower levels / exact rational kernel TV dimensions:',qchecks,dv)
print('direct small native bare/phase-family Schur arc counts:',native_checks)
print('bare lower witness exact rational:',bare,'=',float(bare))
print('PASS: finite structural constituents only; no actual tau or Heisenberg limit evaluation.')
