"""Finite exact-structure and adversarial checks for every-positive-part Casimir mechanism."""
from pathlib import Path
from hashlib import sha256
from itertools import permutations, product
from collections import Counter
import math
import numpy as np
from verify_table_free_markov import hb,hs,star
root=Path(__file__).resolve().parent
src='9cfff5b3bc58abadc5a6323871d7c303afee8e00102f5986e726313d01573d93'
up='4e9cb479720fb3b79f278001c80e031f71185b9c13977014a2ab3f7a7f95eeb5'
rng=np.random.default_rng(411027512);counts=Counter()
def ck(key,x):
    if not bool(x):raise RuntimeError(key)
    counts[key]+=1
def near(name,x,y,t=5e-8):ck(name,np.max(np.abs(np.asarray(x)-np.asarray(y)))<=t)
def pt(A):return (A+A.T)/2
def eig(A):return np.linalg.eigh(pt(A))
def sqrt(A):
    e,z=eig(A);return (z*np.sqrt(np.maximum(0,e)))@z.T
def h(A,us):
    X=sqrt(A);return np.mean([hs(u@X@u.T-X) for u in us])
def make_H(N):
    H=hb(N)[1:];m=len(H);V=H.reshape(m,-1).T/np.sqrt(N)
    D=(1j*(H[:,None]@H[None,:]-H[None,:]@H[:,None])).reshape(m,m,-1)/np.sqrt(N)
    J=np.einsum('xyi,iz->xzy',D,V.conj()).real
    def coeff(U):return np.einsum('it,ij,jv->tv',V.conj(),np.kron(U,U.conj()),V,optimize=True).real
    def K(Q):return np.einsum('ij,ixy,jyz->xz',Q,H,H,optimize=True)
    def gam(Q):return np.einsum('ij,ixu,jxv->uv',Q,J,J,optimize=True)
    def omg(Q,R):return np.einsum('ij,ixu,uv,jyv->xy',Q,J,R,J,optimize=True)
    return H,V,J,K,gam,omg,coeff
def run(N):
    H,V,J,K,gam,om,coeff=make_H(N);m=len(H);Id=np.eye(m)
    near('structure constants are skew in codomain',J+np.transpose(J,(0,2,1)),0)
    us=[Id]*8
    for _ in range(4):
        g=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0];u=coeff(g);us.extend([u,u.T])
    us=np.array(us)
    near('actual field action real orthogonal',us@np.swapaxes(us,1,2),np.broadcast_to(Id,(len(us),m,m)))
    def M(Q):return np.mean(us@Q@np.swapaxes(us,1,2),axis=0)
    def F(Q,R):return np.sum(gam(Q)*R)
    hits=Counter()
    for trial in range(11):
        rank=int(rng.integers(1,m+1));A=rng.normal(size=(m,rank));Q=A@A.T;Q/=np.trace(Q);Sq=sqrt(Q);e,S=eig(Q)
        eigs=rng.uniform(size=m)**2;u=np.linalg.qr(rng.normal(size=(m,m)))[0];T=(u*eigs)@u.T
        R=Sq@T@Sq
        if trial==0:R=Q/1000
        w=np.trace(R);vQ=np.linalg.eigvalsh(K(Q))[-1];delta=1e-8
        ck('random nonspectral subdensity actually dominated',eig(Q-R)[0][0]>-delta)
        ck('physical row variance monotone without 1/w',np.linalg.eigvalsh(K(Q-R))[0]>-delta)
        near('Hermitian normalized trace physical mass',np.trace(K(R))/N,w)
        near('bilinear frame trace equals Casimir trace',np.trace(om(Q,R)),F(Q,R))
        near('independent swap Laplacian energy',F(Q,R),F(R,Q))
        near('true library reversible energy transfer',F(M(Q),R),F(Q,M(R)))
        hits['R']+=hs(R@Q-Q@R)>1e-12
        hq=h(Q,us);hword=sqrt(Q);xx=Q.copy();rr=R.copy();rlevels=[];qlevels=[]
        for j in range(9):
            rlevels.append(rr);qlevels.append(xx)
            dstep=2*(np.trace(Q)-np.trace(sqrt(Q)@hword))
            ck('linear word Hellinger cost not quadratic',dstep<=j*hq+delta)
            ck('canonical square root of the mixture',hs(sqrt(xx)-sqrt(Q))<=2*dstep+delta)
            ck('parent comparison uses unnormalized vR',F(R,xx)<=2*F(R,Q)+16*vQ*j*hq+delta)
            ck('burn-in variance normalized independent of mass',np.linalg.eigvalsh(K(rr/w))[-1]<=N+delta)
            xx,rr,hword=M(xx),M(rr),M(hword)
        for i,j in product(range(5),repeat=2):
            near('reversible word pair exact not factorized',F(rlevels[i],rlevels[j]),F(R,rlevels[i+j]))
            ck('joint R windows bounded by ambient Q tail',F(rlevels[i],rlevels[j])<=F(R,qlevels[i+j])+delta)
        Y=sum(rlevels[1:5])/(4*w)
        near('burnin Cesaro actual normalized',np.trace(Y),1)
        ck('specified probe Cesaro Hellinger bound',h(Y,us)<=20*np.log(m+1)/4)
        gq=gam(Q);Aq=Sq@gq@Sq
        hits['cross']+=hs(Aq@Q-Q@Aq)>1e-11
        for t in (0.,.1,.5,1.,2.,4.,8.,12.):
            e,Z=eig(t*Q-Aq);Tstar=Z[:,e>0]@Z[:,e>0].T
            near('positive part exact dual maximizer',np.maximum(e,0).sum(),np.trace(Tstar@(t*Q-Aq)))
            ck('arbitrary nonspectral effect dual cap',np.trace(T@(t*Q-Aq))<=np.maximum(e,0).sum()+delta)
            near('same operational meaning for all effects',np.trace(Tstar@Aq),F(Q,Sq@Tstar@Sq))
        # Flat near-Lie one-sided trace defect, with no supplied product table.
        d=int(rng.integers(1,m+1));U=np.linalg.qr(rng.normal(size=(m,d)))[0];P=U@U.T;C=P/d
        G=gam(C);O=om(C,C);ell=np.trace((Id-P)@O)
        E=P@G@P-d*P@O@P
        ck('true Casimir-input/true output PSD defect',eig(E)[0][0]>-delta)
        near('squared bracket leakage with no root',np.trace(E),d*ell)
        gval,GV=eig(U.T@(d*O)@U)
        for lam in (0,.05,.22,.52,1,2,5):
            UU=U@GV[:,gval<=lam];P0=UU@UU.T;ww=np.trace(P0)/d
            ck('lower bracket spectral quantile with exactly one loss',F(C,P0/d)<=lam*ww+ell+delta)
    if N>=3:
        ck('actual noncommuting positive-part witnesses',hits['R']>0 and hits['cross']>0)
    # A true Q can be fixed while its positive subdensity is violently nonstationary.
    Q=Id/m;D=np.zeros_like(Q);D[0,0]=1/m
    near('fixed parent',h(Q,us),0);ck('substate does not inherit square-root stationarity',h(D,us)>1e-4)
    if N>=3:
        R1=R;R2=rng.normal(size=(m,2));R2=R2@R2.T
        biased=us[-1]
        ck('dropping inverse labels breaks the transfer',abs(F(biased@R1@biased.T,R2)-F(R1,biased@R2@biased.T))>1e-6)
def clifford():
    # Physical two-level adjoint Clifford rotations SO(3), with exact Haar second moments.
    _,_,_,_,gam,om,_=make_H(2);Is=np.eye(3);us=[]
    for p in permutations(range(3)):
        for s in product((1,-1),repeat=3):
            u=Is[:,p]*np.array(s)
            if np.linalg.det(u)>0:us.append(u)
    ck('true rotation number for finite comparator',len(us)==24);us=np.array(us)
    near('Clifford onecopy exact (comparison only)',np.mean(us,axis=0),np.zeros((3,3)))
    for _ in range(80):
        a=rng.normal(size=3);R=np.outer(a,a)
        val=np.mean([np.sum(gam(R)*(u@R@u.T)) for u in us])
        near('actual same-observable law of finite comparator',val,(8/3)*np.sum(a*a)**2,t=1e-7)
        A=rng.normal(size=(3,2));Q=A@A.T;Q/=np.trace(Q);Y=np.mean(us@Q@np.swapaxes(us,1,2),axis=0)
        near('finite comparator covariance burnin',Y,Is/3)
        w=rng.uniform();rank=rng.integers(1,4);W=rng.normal(size=(3,rank));S=W@W.T;S*=w/np.trace(S)
        yy=np.mean(us@S@np.swapaxes(us,1,2),axis=0)
        near('independent normalized centre lower after linear twirl',np.trace(om(yy,yy)),(8/3)*w*w)
def scalar_level():
    # Exactly compare a doubly-exponential induction and positive-part dual scalar envelope.
    from fractions import Fraction as F
    for a in map(F,(1,2,3)):
        a/=4
        for u in [F(1,3),F(2,3),F(1)]:
            ys=[u]
            for j in range(1,7):
                y=(a/2)**(2**j-1)*u**(2**j)
                ck('common growing word recursion exact',y==a*ys[-1]**2/2);ys.append(y)
            b=a*ys[-1]**2/2;m=u
            for y in ys:
                ck('persistent bracket mass induction',m>=y);m=a*m*m-b
    for ai in (1,2,3,4,7):
        a=F(ai,7)
        for p,q in product(range(22),repeat=2):
            w,t=F(p,21),F(q,17)
            ck('noncommuting effect scalar optimization exact',t*w-a*w*w<=t*t/(4*a))
def main():
    ck('frozen subdensity proof SHA256',sha256((root/'native_all_subdensities_casimir_mass.md').read_bytes()).hexdigest()==src)
    raw=root.parent/'relay-audit/raw-relay/record/checkpoints/dirac-20270101/later-independent-frontiers-2051/stationarity/native_independent_gaussian_bracket_noncollapse_and_weighted_rank.md'
    ck('pinned repair of correlated Gaussian mean',sha256(raw.read_bytes()).hexdigest()==up)
    for n in (2,3,4,5):run(n)
    clifford();scalar_level()
    print('source sha256',src)
    for key in sorted(counts):print(key+':',counts[key])
    print('PASS:',sum(counts.values()),'finite checks incl. genuine noncommuting subeffects, asymmetric transfer and nonstationary subdensity negatives.')
if __name__=='__main__':main()
