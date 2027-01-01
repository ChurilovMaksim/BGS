"""Finite block identities and adversarial simultaneous rank-lift controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json, numpy as np
from collections import Counter, defaultdict


def main():
    rng=np.random.default_rng(202701011649);counts=Counter();worst=defaultdict(float)
    def unit(n):
        q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q*(np.diag(r)/abs(np.diag(r)))
    def check(err,tag,tol=2e-8):
        err=float(err);worst[tag]=max(worst[tag],err);assert err<tol,(tag,err);counts[tag]+=1
    def rank(a,tol=1e-8):return int(np.linalg.matrix_rank(a,tol=tol))
    def lift(D,phases):
        b,d=D.shape;F=np.vstack([np.eye(d),D]);G=F.conj().T@F
        vals,V=np.linalg.eigh(G);Hi=(V/np.sqrt(vals))@V.conj().T
        H=Hi@Hi;Y=F@Hi
        As=[Hi@((1-lam)[:,None]*Hi) for lam in phases]
        Ws=[np.eye(b+d)-Y@((1-lam)[:,None]*Y.conj().T) for lam in phases]
        return H,As,Ws
    # Generic incompatible with any stochastic independence, but true finite commuting full unitary models.
    for d,b in ((5,2),(11,4),(24,7)):
        for _ in range(10):
            D=rng.normal(size=(b,d))+1j*rng.normal(size=(b,d));D*=.08
            lam=np.exp(1j*rng.uniform(-np.pi,np.pi,(4,d)))
            H,As,Ws=lift(D,lam);F=np.vstack([np.eye(d),D]);I=np.eye(d)
            check(np.linalg.norm(D.conj().T@D-(np.linalg.inv(H)-I)),'defect_gram')
            for i,(A,W) in enumerate(zip(As,Ws)):
                check(np.linalg.norm(W.conj().T@W-np.eye(b+d)),'unitary_lift')
                check(np.linalg.norm(np.eye(b+d)-W-F@A@F.conj().T),'full_static_factor')
                check(np.linalg.norm(A@np.linalg.solve(A+A.conj().T,A.conj().T)-H),'raw_metric_inverse')
                for j,(B,V) in enumerate(zip(As,Ws)):
                    C=I-(W@V)[:d,:d];C0=A+B-A@np.linalg.solve(H,B)
                    check(np.linalg.norm(C-C0),'clock_algebra')
                    check(np.linalg.norm(W[:d,d:]@V[d:,:d]-A@(np.linalg.inv(H)-I)@B),'contact_seam')
            for num in (1,2,3,6):
                for _ in range(4):
                    ids=rng.integers(0,len(As),size=num+1);left=Ws[ids[0]][:d,d:];right=As[ids[0]]@D.conj().T
                    for j in ids[1:-1]:
                        left=left@Ws[j][d:,d:];right=right@(np.eye(b)-D@As[j]@D.conj().T)
                    left=left@Ws[ids[-1]][d:,:d];right=right@D@As[ids[-1]]
                    check(np.linalg.norm(left-right),'mixed_contact_words')
    # True pair physical coincidence fixture: exact identity direction and rank N-1.
    for n in (3,4,5,7):
        for _ in range(8):
            R=unit(n);lam=np.exp(1j*rng.uniform(-np.pi,np.pi,n));U=(R*lam)@R.conj().T
            W=np.kron(U,U.conj());B=np.kron(R,R.conj());p=np.array([i*n+i for i in range(n)]);q=np.array([i for i in range(n*n) if i not in p])
            X=B[np.ix_(q,q)].conj().T;Z=B[np.ix_(p,q)].conj().T;D=Z.conj().T@np.linalg.inv(X.conj().T)
            assert rank(D)==n-1
            check(np.linalg.norm(np.ones(n)@D)/np.sqrt(n),'pair_identity_dark')
            A=np.eye(len(q))-W[np.ix_(q,q)];g=np.r_[q,p];F=np.vstack([np.eye(len(q)),D])
            check(np.linalg.norm(np.eye(n*n)-W[np.ix_(g,g)]-F@A@F.conj().T),'pair_physical_factor',1e-6)
            counts['pair_rank_exact']+=1
    # Unitary aperture isometries must be common to all perturbed clock models.
    for d,b in ((8,3),(15,5),(21,7),(30,10)):
        for trial in range(10):
            # Arbitrary left P rephasing + small rank physical defect update.
            D=.15*(rng.normal(size=(b,d))+1j*rng.normal(size=(b,d)))
            change=.01*(rng.normal(size=(b,1))+1j*rng.normal(size=(b,1)))@(rng.normal(size=(1,d))+1j*rng.normal(size=(1,d)))
            if trial%3==0:change*=0
            aperture=unit(b);DD=aperture@(D+change)
            L=np.exp(1j*rng.uniform(-np.pi,np.pi,(5,d)));LL=L.copy();LL[:,1:3]*=np.exp(1j*rng.uniform(-1,1,(5,2)))
            H,A,W=lift(D,L);HH,AA,WW=lift(DD,LL);h=rank(H-HH);assert h==rank(D.conj().T@D-DD.conj().T@DD)
            gram=D.conj().T@D-DD.conj().T@DD;u,s,vh=np.linalg.svd(gram);K=vh.conj().T[:,h:]
            # Compute exact-isometry extension by polar factor of cross Gram map;
            # fill singular complement with matching singular vectors.
            a=D@K;bb=DD@K;u,s,vh=np.linalg.svd(a@bb.conj().T);J=u@vh
            check(np.linalg.norm((D-J@DD)@K),'common_aperture_isometry')
            assert rank(D-J@DD)<=h
            big=np.block([[np.eye(d),np.zeros((d,b))],[np.zeros((b,d)),J]])
            for x,y,w,ww in zip(A,AA,W,WW):
                rv=rank(x-y);rw=rank(w-big@ww@big.conj().T);assert rw<=rv+2*h;counts['simultaneous_rank_lift']+=1
            counts['rank_lift_fixtures']+=1
    print(json.dumps({'status':'PASS','counts':dict(counts),'worst_errors':dict(worst)},indent=2,sort_keys=True))
if __name__=='__main__':main()
