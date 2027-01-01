"""Finite author checks, independent exact Pauli Wick sums and structural negatives."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
from itertools import product
from collections import Counter
import math
import numpy as np
from verify_table_free_markov import hb,orthspan,spin,cov,posroot,hs,star
root=Path(__file__).resolve().parent
src='52d090307bbc6aa58fb9f0fce8c76654e6b66f3fb337bcfeefb974380afc7e92'
up='58bed6437ea73aeb3cd500eb7cd066fee13276f4a502b69855e9cd235a5533e3'
bracket='4e9cb479720fb3b79f278001c80e031f71185b9c13977014a2ab3f7a7f95eeb5'
rng=np.random.default_rng(411027503)
cnt=Counter()
def ck(key,v):
    if not bool(v):raise RuntimeError(key)
    cnt[key]+=1
def near(name,x,y,t=1e-8):ck(name,np.max(np.abs(np.asarray(x)-np.asarray(y)))<=t)
def norm1(x):return np.sum(np.linalg.svd(x,compute_uv=False))
def perturb(B,t):
    g=rng.normal(size=B.shape)+1j*rng.normal(size=B.shape)
    return orthspan(B+t*(g+star(g))/np.sqrt(4*B.shape[-1]))
def layers(B):
    N=B.shape[-1];di=N*N;n=len(B);I=np.eye(N);J=np.eye(di);V,P=cov(B);S=di/n
    K=sum(B@B)/n;k=np.linalg.eigvalsh(K)[-1];t=hs(K-I)/N
    L=np.array([np.kron(b,I) for b in B]);R=np.array([np.kron(I,b.T) for b in B])
    E=sum(L@R)/n
    BB=B[:,None]@B[None,:];T=BB.reshape(n*n,-1).T/(n*np.sqrt(N));Tf=BB.transpose(1,0,2,3).reshape(n*n,-1).T/(n*np.sqrt(N))
    M=T@star(T);C=T@star(Tf);eps=hs((J-P)@T);beta=2*eps+k*t
    near('cross TFlip and real-space compression',n*C,np.mean(L@P@R,axis=0))
    near('rank-independent product adjoint',C,star(C))
    near('uncrossed trace physical factor',np.trace(M),1+t)
    near('symmetric angular covariance',(T+Tf)@star(T+Tf),2*(M+C))
    near('antisymmetric angular covariance',(T-Tf)@star(T-Tf),2*(M-C))
    for D in (L,R):
        near('left and right exact commutator loss',hs(P@D-D@P)/n,2*n*eps)
    ck('row energy [P,E]',hs(P@E-E@P)<=8*k*n*eps+1e-8)
    ck('trace cross defect no root',norm1(P@(E-n*C)@P)<=n*eps+1e-8)
    ck('cross off-plane trace error',norm1(C-P@C@P)<=2*math.sqrt(eps*(1+t))+1e-8)
    e,Z=np.linalg.eigh(E);W=Z[:,e>=.5]@star(Z[:,e>=.5]);m=int(np.sum(e>=.5));tau=np.trace(P@W).real
    near('true soft center zero-angle formula',tau,hs(P@W))
    ck('center canonical angle cap',0<tau+1e-8 and tau<=min(n,m)+1e-8)
    ck('relative angle via actual E',hs(P@W-W@P)<=2*hs(P@E-E@P)+8*hs(W-E)+1e-8)
    ck('product frame trace distance',norm1(M-P/n)<=math.sqrt(beta)+2*math.sqrt(eps*(1+t))+1e-8)
    ck('cross signed tight trace distance',norm1(C)<=tau/n+2*math.sqrt(S*beta/n)+eps+2*math.sqrt(eps*(1+t))+1e-8)
    if tau>1e-9:
        p,q=(P,W) if n<=m else (W,P);a,b=min(m,n),max(m,n)
        Y=p@q@p/tau;Z=q@p@q/tau
        near('both angular covariances unit trace',np.trace(Y),1);near('both angular covariances unit trace',np.trace(Z),1)
        ck('two roots no bad power',hs(posroot(Y)-posroot(Z))<=2*hs(p@q-q@p)/tau+1e-8)
        Is=I.reshape(-1)/np.sqrt(N);trproj=J-np.outer(Is,Is)
        ck('scalar loss one eigenvalue',np.trace(trproj@Y).real>=1-1/tau-1e-8)
        g=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0];u=np.kron(g,g.conj())
        Pp=u@p@star(u);Qp=u@q@star(u);movement=hs(Pp-p)+hs(Qp-q)
        ck('motion of intrinsic candidate',hs(u@posroot(Y)@star(u)-posroot(Y))<=4*movement/tau+1e-8)
        ck('motion of intrinsic candidate',hs(u@posroot(Z)@star(u)-posroot(Z))<=4*movement/tau+1e-8)
    ck('mixed chord cap for E(P)',hs(E@P)<=2*tau+8*S*beta+1e-8)
    ml=P/n
    for j in range(1,7):
        loss=np.trace((J-P)@ml).real
        ck('independent product cap',np.linalg.eigvalsh(k**(j-1)*J/n-ml)[0]>-1e-8)
        ck('projected product loss',loss<=(j-1)**2*k**max(j-2,0)*eps+1e-8)
        Eenergy=np.trace(ml@E@E).real
        ck('shortest chord yields center energy',Eenergy<=2*k**(j-1)*(2*tau+8*S*beta)/n+2*k*k*loss+1e-8)
        ml=np.mean(L@ml@star(L),axis=0)
    return n,m,round(tau,7),round(eps,7)
def matching(positions):
    if not positions:yield ();return
    i=positions[0]
    for j in positions[1:]:
        tail=tuple(x for x in positions if x not in (i,j))
        for pp in matching(tail):yield ((i,j),)+pp
def crossing(pp):return any(i<k<j<l or k<i<l<j for i,j in pp for k,l in pp)
def cycles(pi):
    n=len(pi);seen=set();nc=0
    for j in range(n):
        if j in seen:continue
        nc+=1
        while j not in seen:
            seen.add(j);j=(pi[j]+1)%n
    return nc
def strip_check(pp):
    # All orientations and all shortest chords, including wraparound.
    word=tuple(next(i for i,p in enumerate(pp) if j in p) for j in range(2*len(pp)))
    while word:
        n=len(word);js=[j for j in range(n) if word[j]==word[(j+1)%n]]
        if not js:break
        j=js[0];word=tuple(x for x in word if x!=word[j])
    ck('exhaustive cyclic planar core',bool(word)==crossing(pp))
    if not word:return
    n=len(word);cs=[]
    for j in range(n):
        u=(j+1)%n;inside=[]
        while word[u]!=word[j]:inside.append(word[u]);u=(u+1)%n
        cs.append(inside)
    k=min(map(len,cs))
    for c in cs:
        if len(c)==k:ck('all shortest crossing intervals have distinct leaves',k>0 and len(c)==len(set(c)))
# Four Hermitian Pauli matrices have binary X,Z labels and phase i^(xz)
# in X^x Z^z order. Product twococycle (-1)^(z x') is tracked in Z/4.
Pau=((0,0,0),(1,0,0),(0,1,0),(1,1,1))
def evalpauli(word,labels):
    x=z=phase=0
    for j in word:
        ux,uz,up=Pau[labels[j]];phase=(phase+up+2*z*ux)%4;x^=ux;z^=uz
    if x or z:return 0
    return (1,1j,-1,-1j)[phase]
def wick(pp,flen,exact):
    k=len(pp);n=2*k;p=[0]*n;w=[0]*n
    for l,(i,j) in enumerate(pp):p[i]=j;p[j]=i;w[i]=w[j]=l
    g=(k+1-cycles(p))//2
    ck('genus Planarity signed orientation',g>=0 and (g==0)==(not crossing(pp)))
    val=Fraction(1,2**(2*g))
    if exact:
        # Field GUE(2) tensored with any n_c, versus diagonal (one-copy-only negative).
        num=sum(evalpauli(w,x) for x in product(range(4),repeat=k))
        near('exact spin-half contractions all physical words',num/Fraction(4**k),float(val))
    strip_check(pp);return val
def monomial():
    for N in range(2,8):
        a=np.arange(N);X=np.roll(np.eye(N),1,axis=0);Z=np.diag(np.exp(2j*np.pi*a/N))
        us=[np.kron(u,u.conj()) for j,l in product(range(N), repeat=2) for u in [np.linalg.matrix_power(X,j)@np.linalg.matrix_power(Z,l)]]
        e=np.eye(N).reshape(-1)/np.sqrt(N);dep=np.outer(e,e)
        near('monomial onecopy exact depolarization',np.mean(us,axis=0),dep)
        P=np.diag(np.eye(N).reshape(-1))
        for u in us:near('full monomial preserves a forbidden diagonal',u@P@star(u),P)
        near('soft center can be entire N without dispersion',np.trace(P@P),N)
        # Discrete Gaussian cubature exactly matches second/fourth moments.
        zvals=(0.,math.sqrt(3),-math.sqrt(3));pr=(Fraction(2,3),Fraction(1,6),Fraction(1,6))
        near('diagonal fourth moment equals three not Catalan',sum(float(t)*x**4 for x,t in zip(zvals,pr)),3)
        E=np.diag(np.linspace(.1,2,N));E*=N/np.trace(E);Eflat=(np.mean(us,axis=0)@E.reshape(-1)).reshape(N,N)
        near('onecopy true word flattens only matrix variance',Eflat,np.eye(N))
    # i[zX,zY] has coherent mean and fourth moment, not a centered independent bracket.
    X=np.array([[0,1],[1,0]],complex);g=np.diag([1,1j]);Y=g@X@star(g);M=1j*(X@Y-Y@X)
    v=(0.,math.sqrt(3),-math.sqrt(3));p=np.array([2/3,1/6,1/6]);D=np.array([x*x*M for x in v]);mean=np.einsum('a,aij->ij',p,D)
    near('same-observable nonzero coherent mean',hs(mean)/2,4)
    near('centered Wick exactly twice independent',sum(p[i]*hs(t-mean)/2 for i,t in enumerate(D)),8)
    near('repeated full fourth not centered',sum(p[i]*hs(t)/2 for i,t in enumerate(D)),12)
    near('fresh independent labels distinct',sum(p[i]*p[j]*hs(v[i]*v[j]*M)/2 for i,j in product(range(3),repeat=2)),4)
def main():
    ck('frozen theorem SHA',sha256((root/'native_table_free_center_and_planar_wick.md').read_bytes()).hexdigest()==src)
    ck('frozen table free prerequisite SHA',sha256((root/'table_free_duality_and_markov_projection.md').read_bytes()).hexdigest()==up)
    raw=root.parent/'relay-audit/raw-relay/record/checkpoints/dirac-20270101/later-independent-frontiers-2051/stationarity/native_independent_gaussian_bracket_noncollapse_and_weighted_rank.md'
    ck('actual correlated-Wick prerequisite SHA',sha256(raw.read_bytes()).hexdigest()==bracket)
    rec=[]
    for d,k in ((2,2),(2,3),(3,2)):
        B=np.array([np.kron(b,np.eye(k)) for b in hb(d)])
        q=layers(B);ck('exact factor center equals scalars',q[2]==1);rec.append(q)
        for t in (.007,.09,.38):rec.append(layers(perturb(B,t)))
    for N in (3,4,5):rec.append(layers(spin(N)))
    monomial()
    cats=(1,1,2,5,14,42,132)
    for k in range(1,7):
        pp=tuple(matching(tuple(range(2*k))))
        ck('all pairings enumerated',len(pp)==math.prod(range(1,2*k,2)))
        ck('all planar pairings counted',sum(not crossing(p) for p in pp)==cats[k])
        for p in pp:wick(p,2*k,k<=4)
        for colors in product((0,1),repeat=2*k):
            if k>4:break
            ok=[p for p in pp if all(colors[i]==colors[j] for i,j in p)]
            ck('semicircular matching colour upper',sum(not crossing(p) for p in ok)<=cats[k])
    print('source sha256',src)
    print('finite table-free profiles (n,m,tau,eps):',rec[:5])
    for key in sorted(cnt):print(f'{key}: {cnt[key]}')
    print('PASS:',sum(cnt.values()),'finite checks. Non-independence of repeated Gaussian and exact one-copy/failed dispersion negatives included.')
if __name__=='__main__':main()
