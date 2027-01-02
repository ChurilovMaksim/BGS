"""Finite source-bound controls for genuine routed clocks, DC vs centered covariance, tails and pinching.
Classical or synthetic test families below do not purport to certify the asymptotic BGS estimates."""
from pathlib import Path
from hashlib import sha256
from itertools import product
from fractions import Fraction as F
from collections import Counter
import math
import numpy as np
rng=np.random.default_rng(411027520);ct=Counter();here=Path(__file__).resolve().parent
def ck(k,t):
    if not bool(t):raise RuntimeError(k)
    ct[k]+=1
def near(k,a,b,tol=3e-8):
    ck(k,np.linalg.norm(np.asarray(a)-np.asarray(b))<=tol*(1+np.linalg.norm(b)))
def st(A):return A.conj().T
def hs(A):return np.linalg.norm(A)/math.sqrt(A.shape[1])
def tr(A):return np.trace(A)/len(A)
def mm(X,Y):return tuple(sum(X[2*i+k]*Y[2*k+j] for k in (0,1)) for i in (0,1) for j in (0,1))
I=(1,0,0,1);B=(3,-2,-4,3);BI=(3,2,4,3)
def pw(t,n):
    r=I;z=B if t>=0 else BI;t=abs(t)
    while t:
        if t%2:r=tuple(x%n for x in mm(r,z))
        z=tuple(x%n for x in mm(z,z));t//=2
    return r
def col(X,j):return (X[j],X[j+2])
def arithmetic():
    Y=B
    for _ in range(4):Y=mm(B,Y)
    near('raw fifth power first 41-adic digits',Y,(3363,-2378,-4756,3363))
    ck('exact raw inverse',mm(B,BI)==I)
    for n in range(1,51):
        N=41**n;P=5*41**(n-1)
        for j in (0,1):
            e=col(I,j);ck('single-axis exact full and inverse period',col(pw(P,N),j)==e==col(pw(-P,N),j))
            if n>1:ck('no immediate proper 41-power divisor',col(pw(P//41,N),j)!=e)
            ck('no immediate proper five divisor',col(pw(P//5,N),j)!=e)
            for k in (1,2,-1,-3,17):
                G=pw(P*k,N*41);z=col(G,j);C=col((82,-58,-116,82),j)
                ck('first nonzero tower digit covers signed time',tuple(((z[i]-e[i])//N)%41 for i in (0,1))==tuple(k*c%41 for c in C))
        for t in (0,1,-1,42,n*n,128*n-61):
            A=pw(t,N);J=pw(-t,N);ck('covariant modular inverse for arbitrary dates',tuple(u%N for u in mm(A,J))==I)
    for n in (1,2,3):
        N=41**n;P=5*41**(n-1)
        for j in (0,1):
            e=col(I,j);seen=set();v=e
            for t in range(P):
                ck('entire enumerated arithmetic orbit unrepeated and no antipodal axis',v not in seen and v!=tuple(-u%N for u in e));seen.add(v)
                v=((3*v[0]-2*v[1])%N,(-4*v[0]+3*v[1])%N)
            ck('enumerated orbit closes at claimed minimal period',v==e and len(seen)==P)
def unit(d):
    Q,R=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)));di=np.diag(R);return Q*(di/abs(di))
def basis(n):
    E=[]
    for a in range(n):
        for b in range(a+1,n):
            v=np.zeros((n,n),complex);v[a,b]=1;E.extend([(v+st(v))/math.sqrt(2),1j*(v-st(v))/math.sqrt(2)])
    for k in range(1,n):E.append(np.diag([1]*k+[-k]+[0]*(n-k-1))/math.sqrt(k*(k+1)))
    return np.array(E)
def paired():
    n=2;E=basis(n);d=len(E);D=d*d
    def ad(U):return np.einsum('iab,jab->ij',E.conj(),U@E@st(U))
    # A true cyclic sequence of four-tape adjoints at moving bases, not independent pair-time draws.
    for period in (3,5,7,10):
        U=[unit(n) for _ in range(period)];V=[unit(n) for _ in range(period)];F=[unit(n) for _ in range(period)];O=[unit(n) for _ in range(period)]
        X=[np.kron(ad(f),ad(o)) for f,o in zip(F,O)];J=[np.kron(ad(u),ad(v)) for u,v in zip(U,V)]
        for a,b,x in zip(F,O,X):
            near('retaining both exact traceless character subtractions',tr(x),((abs(np.trace(a))**2-1)/(n*n-1))*((abs(np.trace(b))**2-1)/(n*n-1)))
        for p in range(period):
            G=np.eye(D);A=np.eye(n);B0=np.eye(n);hist=[]
            for t in range(2*period+3):
                j=(p+t)%period
                H=st(G)@X[j]@G;al=st(A)@F[j]@A;bl=st(B0)@O[j]@B0;near('same-clock conjugated paired gate',H,np.kron(ad(al),ad(bl)))
                near('paired routing scalar independent of unwrapped gate height',tr(H),tr(X[j]))
                for s in ({0,t//2,t-1} if t else set()):
                    if s<0 or s>=len(hist):continue
                    Hs,als,bls=hist[s];v=((abs(np.trace(st(als)@al))**2-1)/(n*n-1))*((abs(np.trace(st(bls)@bl))**2-1)/(n*n-1))
                    near('mixed two-time char exact on coupled physical sequence',tr(st(Hs)@H),v)
                hist.append((H,al,bl));G=J[j]@G;A=U[j]@A;B0=V[j]@B0
            Z=np.stack([h.reshape(-1)/math.sqrt(D) for h,al,bl in hist]);id0=np.eye(D).reshape(-1)/math.sqrt(D)
            weights=rng.random(len(Z));weights/=sum(weights);C=st(Z)@(weights[:,None]*Z)
            near('uncentered exact DC component of arbitrary weighted dates',np.vdot(id0,C@id0),sum(w*abs(tr(h))**2 for w,(h,al,bl) in zip(weights,hist)))
            ck('positive covariance largest root dominates DC direction',np.linalg.eigvalsh(C)[-1]+1e-10>=abs(np.vdot(id0,C@id0)))
def classical():
    for m in (5,7,9,11):
        zz=np.exp(2j*np.pi*np.arange(m)/m);nu=rng.uniform(.09,1,m);nu/=sum(nu)
        # genuine nontrivial independent 4-slot product; exact torus pushforward by additive convolution
        s=np.zeros(m)
        for a,b,c,d in product(range(m),repeat=4):s[(a-b-c+d)%m]+=nu[a]*nu[b]*nu[c]*nu[d]
        z=np.array([sum(nu*zz**k) for k in range(m)]);mu=abs(z[1])**4
        for a in range(m):
            for b in range(m):
                near('four-sign physical product tracial covariance independent of absolute order',sum(s*zz**(b-a)),abs(z[(b-a)%m])**4)
                centered=sum(s*(zz**(-a)-mu)*(zz**b-mu))
                near('exact subtraction of both means, not single scalar',centered,abs(z[(b-a)%m])**4-mu*(abs(z[a])**4+abs(z[b])**4)+mu**2)
        ck('counterexample: using equal four variables invalidates tracial product',abs(1-abs(z[1])**4)>.4)
def spectral():
    # Finite eigenangle spectral proofs and fixed-vector vs full-trace normalization controls.
    for K,M,T in product((31,53),(3,5,8),(9,17,50)):
        w=np.exp(2j*np.pi*np.arange(K)/K);p=rng.uniform(.1,1,K);p/=sum(p)
        C=np.array([sum(p*w**k) for k in range(-M+1,M)]);a0=sum(abs(C))
        V=np.array([np.sqrt(p)*w**j for j in range(T)]);theta=rng.uniform(-np.pi,np.pi)
        aa=np.exp(1j*theta*np.arange(T));aa[::3]*=-1
        for j in range(T-M+1):
            Gram=V[j:j+M]@st(V[j:j+M]);ck('all translated panels have bounded Gram by covariance rows',np.linalg.norm(Gram,2)<=a0+1e-8)
            near('full positive panel/Gram nonzero spectrum equivalent',np.linalg.norm(st(V[j:j+M])@V[j:j+M],2),np.linalg.norm(Gram,2))
        D=np.linalg.norm(aa@V/T)**2;ck('entire long adaptive clock sum from panels only',D<=4*a0/min(T,M)+1e-8)
        for t0 in np.linspace(-np.pi,np.pi,13):
            dist=abs(np.angle(w*np.exp(-1j*t0)));Fej=np.array([abs(sum(np.exp(1j*np.arange(M)*x)))**2/M for x in dist])
            ck('full Fejer positive tracial measure bound from lag Fourier coefficients',sum(p*Fej)<=a0+1e-9)
            near('exact signed triangular-weight expectation vs full Fejer',sum(p*Fej),sum((1-abs(k)/M)*sum(p*(w*np.exp(-1j*t0))**k) for k in range(-M+1,M)))
            ck('arc and atom bound without extrapolating far covariance',sum(p[dist<=1/M])<=2*a0/M+1e-9)
    for n in (3,5,7):
        U=unit(n);H=unit(n);W=st(U)@H@U;D=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
        T=sum(np.linalg.matrix_power(D,-j)@W@np.linalg.matrix_power(D,j) for j in range(n))/n
        near('static exact zero-harmonic pinching',T,np.diag(np.diag(W)));near('zero spectral atom in normalized HS',hs(T)**2,sum(abs(np.diag(W))**2)/n)
    for d in (15,31,64):
        A=np.zeros((d,d));A[0,0]=1
        near('exceptional code has norm one despite inverse-dimension tracial budget',hs(A)**2,1/d);ck('global tracial norm bound is not operator bound',np.linalg.norm(A,2)==1)
def tails():
    # Exact finite CP-map Schwarz and common panel splits. Nonorthogonal POVM and unrelated unitary panel pullbacks.
    for n,raw,panels,eta in product((3,7),(28,56),(2,5),(.1,.4)):
        Q,R=np.linalg.qr(rng.normal(size=(raw,n))+1j*rng.normal(size=(raw,n)));trw=np.sum(abs(Q)**2,axis=1)/n
        def aw(f):return st(Q)@(f[:,None]*Q)
        near('positive tracial measurement trace weights sum one',sum(trw),1);GG=[];BB=[];AA=[];bands=[];ws=rng.uniform(.1,1,panels);ws/=sum(ws)
        for j in range(panels):
            g=rng.uniform(0,eta/5,raw)*np.exp(1j*rng.uniform(0,2*np.pi,raw));bad=rng.choice(raw,max(1,raw//16),replace=False);g[bad]=1.1*np.exp(1j*rng.uniform(0,2*np.pi,len(bad)))
            f0=np.where(abs(g)<=eta/3,g,0);f1=g-f0;D=unit(n)
            G=st(D)@aw(f0)@D;B=st(D)@aw(f1)@D;A=st(D)@aw(g)@D
            near('actual panel scalar split through one common positive quantizer',A,G+B);ck('good symbol operator cutoff',np.linalg.norm(G,2)<=eta/3+1e-10)
            bound=sum(trw*abs(f1)**2);ck('bad quadratic tail after positive Stinespring compression',hs(B)**2<=bound+1e-10);GG.append(G);BB.append(B);AA.append(A);bands.append(bound)
        G=sum(w*A for w,A in zip(ws,GG));B=sum(w*A for w,A in zip(ws,BB));A=sum(w*A for w,A in zip(ws,AA));near('whole true clock rotated panels no independence multiplication',A,G+B)
        ck('average tail does not gain false independent-panel exponential',hs(B)<=sum(w*math.sqrt(z) for w,z in zip(ws,bands))+1e-10)
        cnt=sum(np.linalg.svd(A,compute_uv=False)>eta);ck('singular count after norm-bounded companion',cnt/n<=(hs(B)/(eta-eta/3))**2+1e-10)
    for M in range(4,26):
        for T in range(M,5*M+3):
            n=(T+M-1)//M;Ls=[(j+1)*T//n-j*T//n for j in range(n)];ck('exact covering by no tiny remainder panels',sum(Ls)==T and max(Ls)<=M and 3*min(Ls)>=M)
def run():
    for f,sha in [('native_true_boosted_clock_dc_and_power_spectrum.md','4b9793691bd31fd0574436cfa28d462a0f9852752bf95f2093910217c57de0a1'),('boosted_clock_polynomial_tail_addendum.md','615f651c6c64a6c382721f74d3f7a36858f57507b1a5000e71f71addf908cdac')]:
        ck('frozen theorem and tail proof',sha256((here/f).read_bytes()).hexdigest()==sha)
    for f,sha in [('native_all_twist_supercritical_corridor_and_short_path_invisibility.md','98bb92bdab3946962a003714cc5999ad033f331027d88131b32d3c1a8f7a533c'),('native_one_sided_boosted_digit_library_access.md','74d30afcc1b2d4a277622b7d8bc3913035fb04a6243f9fb828055dffdc1179d3'),('native_balanced_holonomy_polynomial_rank_small_set_expansion.md','d9a99265c65c80137c633c1c1e861afb5c4a51cd4b4ad16d7e784b28ed1dce61'),('native_holonomy_subcritical_multiplicativity_and_critical_curvature.md','533631ed85ce6a2fa07563ff4d5a025de32e19109c0fa73fb0eb29fe37e181b3')]:
        ck('exact all-base, all-clock, Gaussian, Gibbs inputs',any(p.is_file() and sha256(p.read_bytes()).hexdigest()==sha for a in [here,*here.parents] for prefix in ('','relay-audit/source727/') for p in [a/(prefix+'mathematics/fixed-map/'+f)]))
    arithmetic();paired();classical();spectral();tails();print(*(k+': '+str(ct[k]) for k in sorted(ct)),sep='\n');print('PASS:',sum(ct.values()),'native arithmetic/finite matrix and scope controls, not infinite clock-tail certification.')
if __name__=='__main__':run()
