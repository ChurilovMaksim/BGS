"""Finite algebra tests only. No numerical inference of literal tiny-tau asymptotics."""
import numpy as np
from scipy.linalg import block_diag
from numpy.polynomial import polynomial as poly
rng=np.random.default_rng(202612312223)
def require(cond,tag):
    if not cond: raise AssertionError(tag)
def random_unitary(n,real=False):
    x=rng.normal(size=(n,n))
    if not real:x=x+1j*rng.normal(size=(n,n))
    q,_=np.linalg.qr(x)
    return q
def hs(A):return np.linalg.norm(A,'fro')
ct=0;worst=0.
for n in [3,5,7,9,13]:
    for k in [2,3,7]:
        for it in range(10):
            # Include near-projection inputs, generic POVMs and rank-correction cases.
            S=[]
            for j in range(k):
                X=rng.normal(size=(n,max(1,n//2)))+1j*rng.normal(size=(n,max(1,n//2)))
                S.append(X@X.conj().T)
            vals,vec=np.linalg.eigh(sum(S))
            C=(vec*(1/np.sqrt(np.maximum(vals,1e-10))))@vec.conj().T
            # Add floor if a random low-rank sum is singular, then re-normalize.
            S=[x+1e-5*np.eye(n) for x in S];vals,vec=np.linalg.eigh(sum(S));C=(vec*(1/np.sqrt(vals)))@vec.conj().T
            B=[C@x@C for x in S]
            roots=[]
            for x in B:
                val,ve=np.linalg.eigh(x);roots.append((ve*np.sqrt(np.maximum(val,0)))@ve.conj().T)
            W=np.vstack(roots)
            P=W@W.conj().T
            D=(n-sum(np.trace(x@x).real for x in B))/n
            E=block_diag(*[P[j*n:(j+1)*n,j*n:(j+1)*n] for j in range(k)])
            require(abs(hs(P-E)**2-n*D)<1e-8,'Naimark defect')
            vals=[];vecs=[]
            for j,x in enumerate(B):
                va,ve=np.linalg.eigh(x)
                for m,v in enumerate(va):
                    z=np.zeros(k*n,complex);z[j*n:(j+1)*n]=ve[:,m]
                    vals.append(v);vecs.append(z)
            sel=np.argsort(vals)[-n:]
            T=np.array([vecs[j] for j in sel]).T
            Pp=T@T.conj().T
            u,_,v=np.linalg.svd(T.conj().T@W);V=T@u@v
            require(hs(V-W)<=hs(Pp-P)+1e-8,'principal angles')
            Pj=[V[j*n:(j+1)*n].conj().T@V[j*n:(j+1)*n] for j in range(k)]
            require(hs(sum(Pj)-np.eye(n))<1e-8,'PVM sum')
            require(max(hs(a@a-a) for a in Pj)<1e-8,'PVM idempotence')
            z=np.exp(2j*np.pi*rng.random(k));Y=sum(a*(b-c) for a,b,c in zip(z,Pj,B))
            require(hs(Y)<=2*hs(V-W)+1e-8,'weighted difference')
            l1=sum(np.linalg.svd(b-c,compute_uv=False).sum() for b,c in zip(Pj,B))
            require(l1<=2*np.sqrt(n)*hs(V-W)+1e-8,'summed trace distance')
            U=random_unitary(n)
            a=np.array([[np.trace(B[j]@U@B[i]@U.conj().T).real/n for i in range(k)] for j in range(k)])
            b=np.array([[hs(Pj[j]@U@Pj[i])**2/n for i in range(k)] for j in range(k)])
            require(np.abs(a-b).sum()<=2*l1/n+1e-8,'transition l1')
            Eij=np.eye(k,dtype=bool)|np.roll(np.eye(k,dtype=bool),1,axis=0)
            sparse=sum(Pj[j]@U@Pj[i] for j in range(k) for i in range(k) if Eij[j,i])
            require(abs(hs(U-sparse)**2/n-b[~Eij].sum())<1e-8,'sparse exact')
            require(np.linalg.norm(sparse,2)<=np.sqrt(2)+1e-8,'row degree')
            ct+=1
print('orthogonal POVM and sparse block replay',ct)
ct=0;coeffs=0;negative_controls=0
for dim in [5,9,15,21]:
    for i in range(15):
        r=min(dim-1,1+dim//2)
        theta=rng.uniform(-np.pi,np.pi,(dim-1)//2)
        blocks=[np.ones((1,1))]+[np.array([[np.cos(x),-np.sin(x)],[np.sin(x),np.cos(x)]]) for x in theta]
        Q0=block_diag(*blocks)
        O=random_unitary(dim,True);Q=O@Q0@O.T
        P=random_unitary(dim,True)[:,:r]
        D=P.T@O[:,:1]@O[:,:1].T@P
        rho=np.exp(-.6/31)
        H=P.T@np.linalg.solve(np.eye(dim)-rho*Q,np.eye(dim)-O[:,:1]@O[:,:1].T)@P
        for q in [.0,.2,.7,.95,.999]:
            eps=1-q;A=q*np.eye(r)+eps*(D+H);J=eps*np.linalg.solve(A,D)
            lam=np.linalg.eigvals(J);require(np.max(np.abs(1-lam))<=1+1e-10,'disk')
            require(np.max(np.abs(lam)**2-eps*lam.real)<=1e-10,'lens')
            C=np.eye(r)-J
            for m in [1,2,3,5,20,80,500]:
                v=r-np.trace(np.linalg.matrix_power(C,m))
                require(-1e-9<=v<=2*r+1e-9,'sign')
                coeffs+=1
            for z in [rho,rho*np.exp(.3j),rho*np.exp(-1.5j)]:
                B=q*np.eye(r)+eps*(D/(1-z)+H)
                # Compare normalized determinant ratio directly, avoiding overflow.
                lhs=np.linalg.det(B)/np.linalg.det(A)*(1-z)**r
                rhs=np.linalg.det(np.eye(r)-z*C)
                require(abs(lhs-rhs)<1e-7*max(1,abs(rhs)),'det')
                ct+=1
print('stationary determinants',ct,'nonnegative coefficient predicates',coeffs)
# Exact scalar negative-tail adverse (no tiny-tau native inference).
M=41
def w(t):return np.maximum(0,4-16*np.abs(t-1.5))**2
for p in [41,101,149,10001]:
    N=p*p*M;L=(p+1)//2
    # finite-field realization only for admissible p; scalar limit independent of finite-field claims.
    k=np.arange(int(np.ceil(1.25*N/L)),int(np.floor(1.75*N/L))+1)
    b=2*np.pi*L/(3*N)
    v=(M-20)*np.ones_like(k)+20*(2*np.cos(k*b)-np.cos(b)**k)
    result=L/(N*M)*np.sum(w(k*L/N)*v)
    require(result< -2.4,'negative tail adverse')
    negative_controls+=1
print('negative-tail scalar controls',negative_controls)
