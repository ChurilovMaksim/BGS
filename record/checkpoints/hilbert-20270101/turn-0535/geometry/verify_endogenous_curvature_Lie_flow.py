"""Finite exact-identity controls of the self-generated covariance flow, partitions, Jacobi and Lie-ideal gap."""
if not __debug__: raise RuntimeError("Run without -O/-OO: exact checks must not be stripped.")
import json,itertools
import numpy as np
from numpy.linalg import norm,eigh,eigvalsh
from scipy.integrate import solve_ivp
def Hbasis(d):
    z=[]
    for i in range(d):
        for j in range(i):
            q=np.zeros((d,d),complex);q[i,j]=q[j,i]=1/np.sqrt(2);z.append(q)
            q=np.zeros((d,d),complex);q[i,j]=1j/np.sqrt(2);q[j,i]=-1j/np.sqrt(2);z.append(q)
        if i:
            q=np.zeros((d,d));q[:i,:i]=np.eye(i);q[i,i]=-i;z.append(q/np.sqrt(i*i+i))
    return np.array(z)*np.sqrt(d)
def haar(d):
    q,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))); return q*(np.diag(r)/np.abs(np.diag(r)))

rng=np.random.default_rng(411004)
def realorth(n):return np.linalg.qr(rng.normal(size=(n,n)))[0]
def physics(d,checks):
    E=Hbasis(d); n=len(E); B=np.einsum('xij,abij->axb',E.conj(),1j*(E[:,None]@E[None,:]-E[None,:]@E[:,None]),optimize=True).real/d
    assert np.max(abs(B+B.transpose(0,2,1)))<1e-10
    g=haar(d);ad=np.einsum('aij,bij->ab',E.conj(),g@E@g.conj().T).real/d
    H=np.eye(n);U=realorth(n); p=np.exp(-np.linspace(0,9,n));p/=p.sum();x=(U*p)@U.T
    def derivative(_,f,details=False):
        X=f.reshape(n,n);l,v=eigh(X)
        k=np.einsum('as,aib->sib',v,B,optimize=True)
        s=np.einsum('s,sij,sjk->ik',l,k,k,optimize=True)
        brown=(s@X+X@s)/2 -np.einsum('s,sij,jk,skl->il',l,k,X,k,optimize=True)
        diff=(ad@X@ad.T+ad.T@X@ad)/2-X+brown
        if not details:return diff.ravel()
        z=np.einsum('ia,sij,jb->sab',v,k,v,optimize=True);u=v.T@ad@v
        w=np.einsum('s,sab,sab->ab',l,z,z,optimize=True)+(u*u+u.T*u.T)/2
        loss=(np.log(l)[:,None]-np.log(l)[None,:])*(l[:,None]-l[None,:])
        prod=(w*loss).sum()/2
        assert abs(prod+np.trace(diff@((v*np.log(l))@v.T)))<2e-8
        assert np.max(abs(np.diag(v.T@diff@v)-((l[None,:]-l[:,None])*w).sum(1)))<1e-10
        # Push the Brownian derivative through a separate physical collective sum J(A).
        I=np.eye(d);J=np.array([np.kron(e,I)+np.kron(I,e) for e in E]);sj=np.einsum('ab,aik,bkl->il',X,J,J,optimize=True)
        Bj=np.einsum('as,aij->sij',v,J);dsj=np.einsum('ab,aik,bkj->ij',brown,J,J,optimize=True)
        rhs=np.einsum('s,sik,kl,slj->ij',l,Bj,sj,Bj,optimize=True)-sj@sj
        assert norm(dsj-rhs)<2e-8
        checks['entropy_Casimir_identities']+=1
        for width,off in itertools.product([.18,.7,1.9],[.01,.07,.17]):
            tag=np.floor((-np.log(l)+off)/width).astype(int);cross=tag[:,None]!=tag[None,:]
            exits=(w*l[None,:]*cross).sum()
            field=np.transpose(z,(0,2,1))**2  # input A, input B, output
            mass=l[:,None,None]*l[None,:,None]*field
            # Enforced independent input variables A and B. These are independent mathematical tests, not independent physical pulses.
            in1=(tag[:,None,None]!=tag[None,None,:]);in2=(tag[None,:,None]!=tag[None,None,:]);diffbin=(tag[:,None,None]!=tag[None,:,None])
            assert (mass*diffbin).sum()<=2*(mass*in2).sum()+2e-11
            assert (mass*in2).sum()<=exits+2e-11
            assert abs((mass*in1).sum()-(mass*in2).sum())<1e-10
            checks['bin_crossing_and_cross_commuting']+=1
        return float(prod)
    sol=solve_ivp(derivative,[0,.9],x.ravel(),atol=2e-11,rtol=2e-10,t_eval=[0,.03,.17,.48,.9])
    old=-1
    for v in sol.y.T:
        l=eigvalsh(v.reshape(n,n));s=-(l*np.log(l)).sum();assert l[0]>0 and abs(l.sum()-1)<2e-10 and s>=old-1e-10;old=s
        derivative(0,v,True)
    # Endomorphism Casimir on the actual Lie algebra su(d).
    for codim in [1,2,3]:
        U=realorth(n);r=n-codim; V=U[:,:r]; P=V@V.T;p=rng.random(r)+.1;p/=p.sum()
        K=np.einsum('as,aij->sij',V,B); zeta=0;gapmat=np.zeros((n*n,n*n))
        for i,k in enumerate(K):
            D=np.kron(k,H)+np.kron(H,k)  # row-major K F-F K, K skew
            gapmat+=p[i]*(D.T@D)
            zeta+=p[i]*sum(p[j]*norm((H-P)@k@V[:,j])**2 for j in range(r))
        w,q=eigh(gapmat);null=q[:,w<1e-8];gap=w[w>=1e-8].min()
        Y=(null@(null.T@P.ravel())).reshape(n,n);l,v=eigh(Y);Pi=v[:,l>=.5]@v[:,l>=.5].T
        assert norm(P-Pi)**2/r<=8*zeta/(r*p.min()*gap)+1e-8
        assert max(norm(Pi@k-k@Pi) for k in K)<1e-7
        # Exact matrix Lie Jacobi for compressed randomized inputs; mean squared loss upper from physical Casimir.
        co=np.einsum('ki,skj,jt->ist',V,K,V) # output i, first s, second t
        J=np.einsum('isj,jtu->istu',co,co); JJ=J+J.transpose(0,2,3,1)+J.transpose(0,3,1,2)
        actual=np.einsum('iabc,iabc,a,b,c->',JJ,JJ,p,p,p,optimize=True)
        Eb=np.einsum('aj,aik->jik',V,E);S=np.einsum('s,sij,sjk->ik',p,Eb,Eb,optimize=True)
        assert actual<=36*eigvalsh(S).max()*zeta+1e-10
        checks['physical_ideal_rounding_and_projected_Jacobi']+=1
if __name__=="__main__":
    c=dict(entropy_Casimir_identities=0,bin_crossing_and_cross_commuting=0,physical_ideal_rounding_and_projected_Jacobi=0)
    for d in [3,4]:physics(d,c)
    print(json.dumps(dict(seed=411004,**c),sort_keys=True,indent=2))
