#!/usr/bin/env python3
"""Independent finite controls for exact #519 TRACE1566.
Synthetic Parry word chain, collective high representation, nonnormal matrices;
not a verification of native physical holonomy/rank inputs or an actual high gap.
"""
import itertools, math
import numpy as np

rng=np.random.default_rng(814063)

def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    Q,R=np.linalg.qr(z)
    return Q*(R.diagonal()/abs(R.diagonal()))[None,:]

def op(A): return np.linalg.norm(A,2)
def nuc(A): return np.linalg.svd(A,compute_uv=False).sum()
def hs2(A): return float(np.linalg.norm(A,'fro')**2)

# Fixed primitive nonuniform Parry chain, distinct from uniform full shift.
Adj=np.array([[1,1],[1,0]],int); lv=(1+np.sqrt(5))/2
r=np.array([lv,1.]); pis=r*r/(r@r) # symmetric symbol adjacency
T=Adj*r[None,:]/(lv*r[:,None])

def words(w):
    states=[x for x in itertools.product(range(2),repeat=w) if all(Adj[x[i],x[i+1]] for i in range(w-1))]
    p=np.array([pis[x[0]]*np.prod([T[x[i],x[i+1]] for i in range(w-1)]) for x in states])
    G=np.array([[int(a[1:]==b[:-1] and Adj[a[-1],b[-1]]) for b in states] for a in states])
    P=np.array([[G[i,j]*T[a[-1],b[-1]] for j,b in enumerate(states)] for i,a in enumerate(states)])
    assert np.max(abs(p@P-p))<1e-14
    return states,p,G,P

# C2: actual endpoint count and nonuniform conditional Parry bridge probability.
clock_checks=0
for w in range(1,5):
    st,pi,G,P=words(w)
    rr=np.array([r[x[-1]] for x in st])
    Cstar=(pis/r).sum()*r.sum()
    for t in range(0,w+8):
        J=np.linalg.matrix_power(G,t)
        Pt=np.linalg.matrix_power(P,t)
        good=J>0
        exact=lv**(-t)*rr[None,:]/rr[:,None]
        assert np.max(abs(Pt[good]/J[good]-exact[good]))<1e-13
        if t<=w: assert J.max()==1 # v-1=w
        if t>=w+1: # here primitive exponent ell_*=2, t>=v-2+2=w+1
            assert good.all()
            Ct=float(np.sum(pi[:,None]*Pt/J))
            target=Cstar*lv**(w-1-t)
            assert abs(Ct-target)<1e-12
            # Necessary high-frame lower bound for N in several dimensions.
            for N in [3,5,11]:
                rhs=(N*N-2)**2*Ct-2
                # Nonnegative positive-part lower gives at least the averaged uncut lower.
                clipped=float(np.sum(pi[:,None]*Pt*np.maximum((N*N-2)**2/J-2,0)))
                assert clipped+1e-10>=rhs
        clock_checks+=1
print('C2 endpoint probability/count and short unique bridges',clock_checks)

# Actual degree-two high projector from the SU(N) collective Weyl Casimir.
# High degree = N^4 - 4N^2 + 2. Finite N=3 collective representation only.
N=3;d=N*N;I=np.eye(N);Id=np.eye(d)
Cas=np.zeros((d*d,d*d),complex)
for i in range(N):
    for j in range(N):
        E=np.zeros((N,N));E[i,j]=1
        a=np.kron(E,I)-np.kron(I,E.T)
        A=np.kron(a,Id)+np.kron(Id,a)
        Cas+=A.conj().T@A/N
vals,V=np.linalg.eigh(Cas)
H=V[:,vals>2+1e-8];dh=H.shape[1]
assert dh==N**4-4*N*N+2

def rho(U):
    a=np.kron(U,U.conj());return np.kron(a,a)
def high(U):
    Y=rho(U)@H;P=H.conj().T@Y
    assert np.linalg.norm(Y-H@P,'fro')<2e-12
    return P

def chi(U):
    x=abs(np.trace(U))**2;return x*x-4*x+2

st,pi,G,P=words(2);ns=len(st)
U={(i,j):haar(N) for i in range(ns) for j in range(ns) if G[i,j]}
R={k:high(V) for k,V in U.items()}
L=np.zeros((ns*dh,ns*dh),complex)
for (i,j),A in R.items(): L[j*dh:(j+1)*dh,i*dh:(i+1)*dh]=np.sqrt(pi[i]/pi[j])*P[i,j]*A
assert op(L)<1+1e-12

def paths(i,t):
    z=[(i,np.eye(N,dtype=complex))]
    for _ in range(t): z=[(j,U[(k,j)]@A) for k,A in z for j in range(ns) if (k,j) in U]
    return z

def frames(t):
    Lt=np.linalg.matrix_power(L,t);Pt=np.linalg.matrix_power(P,t)
    F=0.;hs=[]
    for i in range(ns):
        Gs=np.eye(dh,dtype=complex)
        for j in range(ns):
            if Pt[i,j]<=0:continue
            K=np.sqrt(pi[j]/pi[i])*Lt[j*dh:(j+1)*dh,i*dh:(i+1)*dh]
            B=K/Pt[i,j]
            F+=pi[i]*Pt[i,j]*hs2(B)
            Gs-=Pt[i,j]*(B.conj().T@B)
        hs.append(float(np.linalg.eigvalsh(Gs)[0]))
    eta=float(np.max(abs(Pt/pi[None,:]-1)))
    assert min(hs)>-1e-10
    assert (1-eta)*F-1e-9<=hs2(Lt)<=(1+eta)*F+1e-9
    return F,float(np.dot(pi,hs)),Lt,eta

pair_checks=0
for t in range(1,6):
    J=np.linalg.matrix_power(G,t);Pt=np.linalg.matrix_power(P,t);Lt=np.linalg.matrix_power(L,t)
    for i in range(ns):
        ps=paths(i,t)
        for j in range(ns):
            if not J[i,j]:continue
            mats=[A for end,A in ps if end==j];assert len(mats)==J[i,j]
            F=float(np.mean([chi(A.conj().T@B) for A in mats for B in mats]))
            assert F>=max((N*N-2)**2/J[i,j]-2,0)-1e-10
            B=np.mean([high(A) for A in mats],axis=0)
            assert abs(F-hs2(B))<1e-10
            K=np.sqrt(pi[j]/pi[i])*Lt[j*dh:(j+1)*dh,i*dh:(i+1)*dh]
            assert np.linalg.norm(K-Pt[i,j]*B,'fro')<1e-10
            pair_checks+=1
print('C1 high-character/Gram and actual weighted word transfer endpoint checks',pair_checks,'high dimension',dh)

# Q with actual finite high-frame and scalar relative mixing, and half-clock readout.
# Backward preparation minorization equals min P^J(i,j)/pi[j] in this toy chain.
t=6;J0=4;prep=np.linalg.matrix_power(P,J0)
cD=float(np.min(prep/pi[None,:]));F,hbar,_,_=frames(t);delta=cD*hbar;a=t+J0
assert op(np.linalg.matrix_power(L,a))**2<=1-delta+1e-10
m1=3;s0=.7;A=np.linalg.matrix_power(L,m1);sv=np.linalg.svd(A,compute_uv=False)
Rnk=int(np.count_nonzero(sv>=s0));dim=L.shape[0]
q=math.ceil(math.log(dim/1e-5)/abs(math.log(s0)));m0=q*m1
# Exact finite S1 and S2, even though no native rank bound is claimed.
for q0 in [1,2,3,5,q]:
    assert nuc(np.linalg.matrix_power(A,q0))<=float(np.sum(sv**q0))+1e-9
    assert nuc(np.linalg.matrix_power(A,q0))<=Rnk+dim*s0**q0+1e-9
q_burn=3 # use a shorter finite burn-in here so Q1 lower readouts are non-tiny
m0=q_burn*m1
burn=Rnk+dim*s0**q_burn
q_checks=0;q1_checks=0
for m in [m0,m0+a,m0+2*a,m0+3*a]:
    E,_,Lm,eta=frames(m);assert eta<.5
    j=(m-m0)//a;bound=burn*(1-delta)**j
    assert E<=(bound/(1-eta))+1e-9
    assert abs(np.trace(Lm))<=burn*(1-delta)**(j/2)+1e-9
    uh=m//2;Eh,_,Lh,etah=frames(uh)
    assert abs(np.trace(Lm))<=(1+etah)*Eh+1e-9
    if j>0 and E>1e-30:
        assert hbar<=math.log(burn/((1-eta)*E))/(cD*j)+1e-9
        q1_checks+=1
    q_checks+=1
assert q1_checks>=2
print('S1, Q/Q1 and half-clock actual toy high transfer',q_checks,q1_checks,'dim, low-block rank, burn-in, gap',dim,Rnk,m0,delta)

# Generic nonnormal contraction with prescribed singular values and exact S1.
D=25;R0=3;s0=.5
S=np.r_[1,.96,.8,np.linspace(.49,.04,D-R0)];A=haar(D)@np.diag(S)@haar(D)
assert np.linalg.norm(A.conj().T@A-A@A.conj().T,'fro')>.1
q0=math.ceil(4*math.log(5)/abs(math.log(s0)))
for j in range(1,q0+1):
    Aj=np.linalg.matrix_power(A,j)
    assert nuc(Aj)<=sum(S**j)+1e-12
    assert nuc(Aj)<=R0+D*s0**j+1e-12
assert nuc(np.linalg.matrix_power(A,q0))<=R0+5**(-2)+1e-12
print('S1/S2 nonnormal Schatten powers, q',q0)

# Explicit collective parity-Weyl rare gates on N=3, rank bound not a gap.
I=np.eye(N);X=np.roll(I,1,axis=0);Z=np.diag(np.exp(2j*np.pi*np.arange(N)/N))
W=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a,b in itertools.product(range(N),repeat=2)]
PW=sum(high(T) for T in W)/N**2
assert np.linalg.norm(PW@PW-PW,'fro')<1e-12
assert np.linalg.matrix_rank(PW,tol=1e-9)==N*N-2
Parity=I[:,(-np.arange(N))%N]
F=np.exp(2j*np.pi*np.arange(N)[:,None]*np.arange(N)[None,:]/N)/np.sqrt(N)
Gm=np.diag(np.exp(2j*np.pi*np.array([np.sqrt(2),np.sqrt(3),-np.sqrt(2)-np.sqrt(3)])))
A0=high(Parity)@PW;eps=np.exp(-N)
A=(1-2*eps)*A0+eps*high(Parity@Gm)@PW+eps*high(Parity@F)@PW
assert op(A-A0)<=4*eps+1e-12
for m in range(1,5):
    Am=np.linalg.matrix_power(A,m);A0m=np.linalg.matrix_power(A0,m)
    assert op(Am-A0m)<=4*m*eps+1e-12
    sv=np.linalg.svd(Am,compute_uv=False)
    assert sv[N*N-3]>=1-4*m*eps-1e-12
    assert hs2(Am)>=(N*N-2)*max(0,1-4*m*eps)**2-1e-12
    assert nuc(Am)<=N*N-2+1e-12
print('rare-gate collective high survival despite low rank and nuclear cap',N,N*N-2)

# Nilpotent nonnormal shift, trace-zero but positive HS survival; SVD two-unitary average.
R=25;S=np.diag(np.ones(R-1),1);U,s,Vh=np.linalg.svd(S);z=np.sqrt(1-s*s)
V1=U@np.diag(s+1j*z)@Vh;V2=U@np.diag(s-1j*z)@Vh
assert np.linalg.norm((V1+V2)/2-S)<1e-12
assert np.linalg.norm(V1.conj().T@V1-np.eye(R))<1e-12
for m in [1,2,6,12,24]:
    Sm=np.linalg.matrix_power(S,m);assert np.trace(Sm)==0 and abs(hs2(Sm)-(R-m))<1e-12 and op(Sm)==1
print('zero trace cannot force frame gap shift fixture',R)

# Central normalized-column loss on polylog toy clocks, not native holonomy.
# Small unitary edge turns keep a nonempty right singular subspace over the
# clock, and a real nonnormal weighted predecessor transfer is used.
for NN in [10**3,10**5,10**8]:
    m=int(math.ceil(math.log(NN)**2*math.log(math.log(NN))))
    h=int(math.ceil(math.log(NN)))
    dd=3
    K=np.zeros((ns*dd,ns*dd),complex)
    for i in range(ns):
        for j in range(ns):
            if not G[i,j]:continue
            X=rng.normal(size=(dd,dd))+1j*rng.normal(size=(dd,dd));X=(X+X.conj().T)/2
            la,vec=np.linalg.eigh(X);Uij=(vec*np.exp(1j*la/m**2))@vec.conj().T
            K[j*dd:(j+1)*dd,i*dd:(i+1)*dd]=np.sqrt(pi[i]/pi[j])*P[i,j]*Uij
    assert op(K)<1+1e-12
    _,ss,Vh=np.linalg.svd(np.linalg.matrix_power(K,m));good=ss>.9
    assert good.any()
    cur=Vh.conj().T[:,good];dc=cur.shape[1]
    loss=[]
    for k in range(m):
        nex=K@cur;Delta=(hs2(cur)-hs2(nex))/dc
        assert Delta>=-1e-12
        loss.append(max(0.,Delta));cur=nex
    assert hs2(cur)/dc>.9**2 and sum(loss)<=1+1e-12
    blocklen=4*h+4;b=m//blocklen
    assert b>=1
    blocks=[sum(loss[i*blocklen:(i+1)*blocklen]) for i in range(b)]
    j=int(np.argmin(blocks));assert blocks[j]<=1/b+1e-12
    center=j*blocklen+2*h+2
    for k in [center-h,center]:
        res=sum(np.sqrt(loss[k+i]) for i in range(h))
        assert res<=np.sqrt(h*blocks[j])+1e-10
        assert res<=6*h/np.sqrt(m)+1e-10
    print('polylog central normalized-column Jensen-loss fixture',NN,m,h,dc)
