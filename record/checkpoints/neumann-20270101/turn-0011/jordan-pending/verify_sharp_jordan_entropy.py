"""Finite author gate: literal parity-word encoding/decoding, Gaussian cubature, native-input transfers."""
from pathlib import Path
from hashlib import sha256
from itertools import product
from collections import Counter
import math
import numpy as np
from verify_table_free_markov import hb,hs,star
from verify_subdensity_casimir import make_H
root=Path(__file__).resolve().parent
src='e5bf13b8c48b18c4ffa438251068b9135c0eb46506b2b9f6c7a280d9b438ed86'
up='9cfff5b3bc58abadc5a6323871d7c303afee8e00102f5986e726313d01573d93'
rng=np.random.default_rng(411027513);ct=Counter()
def ck(key,x):
    if not bool(x):raise RuntimeError(key)
    ct[key]+=1
def near(name,x,y,t=5e-8):ck(name,np.max(np.abs(np.asarray(x)-np.asarray(y)))<=t)
def sym(n):
    U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    D=np.ones(n);D[:int(rng.integers(1,n))]=-1
    return (U*D)@star(U)
def binH(p):
    p=min(1.,max(0.,p));return 0. if p<1e-14 or p>1-1e-14 else -p*math.log2(p)-(1-p)*math.log2(1-p)
def ent(A):
    e=np.linalg.eigvalsh((A+star(A))/2);e=e[e>1e-13];return -np.sum(e*np.log2(e))
def encode(U):
    r=len(U);N=U[0].shape[0];A=np.array([np.kron(a,a.conj()) for a in U]);I=np.eye(N*N)
    for K in A:
        near('actual two-outcome involution',K@K,I);near('outcome selfadjoint',K,star(K))
    xs=list(product((0,1),repeat=r));ys=[];Bs=[]
    for x in xs:
        y=tuple((sum(x)-b)%2 for b in x);ys.append(y)
        if r%2==0:ck('even parity invertible for every bit string',tuple((sum(y)+b)%2 for b in y)==x)
        B=np.eye(N,dtype=complex)
        for k,b in enumerate(x):
            if b:B=B@U[k]
        Bs.append(B.reshape(-1)/np.sqrt(N))
    B=np.array(Bs);ys=np.array(ys);ck('exact parity map rank loss in odd case',len(set(map(tuple,ys)))==2**(r-r%2))
    if r%2: return
    rho=np.mean(B[:,:,None]*B[:,None,:].conj(),axis=0);h0=ent(rho);ck('actual encoding dimension bounded',h0<=2*math.log2(N)+1e-8)
    ps=[];chis=[];total=0.
    for i,ui in enumerate(U):
        sq=np.einsum('bi,ij,bj->b',B.conj(),A[i],B).real
        c=np.mean((1-2*ys[:,i])*sq);p=(1-c)/2;ps.append(p)
        b=ui.reshape(-1)/np.sqrt(N);z=b.copy()
        for j in reversed(range(r)):z=(z+(1 if i==j else -1)*A[j]@z)/2
        near('literal parity-word decoder equals ordered projected path',np.vdot(b,z),c)
        errs=sum(hs(ui@uj+uj@ui)/N for j,uj in enumerate(U) if i!=j)
        total+=errs/2
        ck('projector union bound linear squared anticommutators',p<=errs/4+1e-9)
        R0=2*np.mean((1-ys[:,i])[:,None,None]*B[:,:,None]*B[:,None,:].conj(),axis=0)
        R1=2*rho-R0;chi=h0-(ent(R0)+ent(R1))/2;chis.append(chi)
        ck('actual conditional ensembles dominate direct-bit decoding',chi>=1-binH(p)-1e-8)
    ck('no simultaneous decoder assumed',sum(chis)<=h0+1e-8)
    ck('average binary Holevo Nayak entropy',r*(1-binH(np.mean(ps)))<=2*math.log2(N)+1e-8)
    ck('all pair error coefficient',np.mean(ps)<=total/(2*r)+1e-8)
    return sum(ps)/r,h0
def cliff(m):
    I=np.eye(2);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1])
    def kron(a):
        u=np.array([[1.]])
        for b in a:u=np.kron(u,b)
        return u
    U=[]
    for i in range(m):
        for s in (X,Y):U.append(kron([Z]*i+[s]+[I]*(m-1-i)))
    return U
def gauss(B):
    r,N,_=B.shape;K=np.sum(B@B,axis=0);F=0.
    for a,b in product(B,repeat=2):F+=hs(a@b+b@a)/N
    v=(-np.sqrt(3),0.,np.sqrt(3));p=(1/6,2/3,1/6);spread=0;ed=0
    for idx in product(range(3),repeat=r):
        w=np.prod([p[i] for i in idx]);a=np.einsum('i,ijk->jk',[v[i] for i in idx],B)
        a2=a@a;spread+=w*hs(a2-K)/N
        e,u=np.linalg.eigh(a);U=(u*np.where(e>=0,1.,-1.))@star(u)
        ck('pointwise polar sign including zero',hs(a-U)<=hs(a2-np.eye(N))+1e-8)
        ed+=w*hs(a-U)/N
    near('centered Gaussian fourth Wick exactly half Jordan',spread,F/2)
    ck('mean squared polar loss',ed<=F/2+hs(K-np.eye(N))/N+1e-8)
    return F
def transfers(N):
    H,V,J,K,gMinus,om,coeff=make_H(N);r=len(H)
    X,Y=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0],np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
    u,v=coeff(X),coeff(Y);U=np.array([np.eye(r)]*4+[u,u.T,v,v.T]);Id=np.eye(N)
    def M(Q):return np.mean(U@Q@np.swapaxes(U,1,2),axis=0)
    # Jordan output contains scalar, so build physical full Hilbert coefficient columns.
    A=(H[:,None]@H[None,:]+H[None,:]@H[:,None]).reshape(r,r,-1)/np.sqrt(N)
    def jordan(Q,R):return np.einsum('ij,kl,ikx,jly->xy',Q,R,A,A.conj(),optimize=True)
    def f(Q,R):return np.trace(jordan(Q,R)).real
    iscal=Id.reshape(-1)/np.sqrt(N);P=np.eye(N*N)-np.outer(iscal,iscal)
    for _ in range(20):
        d=int(rng.integers(1,r+1));g=rng.normal(size=(r,d));Q=g@g.T;Q/=np.trace(Q);e,S=np.linalg.eigh(Q);Sq=(S*np.sqrt(np.maximum(0,e)))@S.T
        v0=np.linalg.qr(rng.normal(size=(r,r)))[0];T=(v0*rng.uniform(size=r))@v0.T;R=Sq@T@Sq;w=np.trace(R)
        O=jordan(Q,R);O0=P@O@P
        near('scalar Jordan exact contraction',np.vdot(iscal,O@iscal),4*np.trace(Q@R))
        near('Lie plus Jordan complementary Casimir sum',f(Q,R)+np.trace(gMinus(Q)@R),4*np.trace(K(Q)@K(R))/N)
        near('Jordan positive transfer with inverse labels',f(M(Q),R),f(Q,M(R)))
        ck('traceless covariance cap despite scalar subtraction',np.linalg.eigvalsh(O0)[-1]<=4*np.linalg.eigvalsh(K(Q))[-1]*np.linalg.eigvalsh(Q)[-1]+1e-8)
        near('positive PSD second moment after subtracting scalar',np.trace(O0),f(Q,R)-4*np.trace(Q@R))
        rz=R.copy();qz=Q.copy()
        for j in range(6):
            rr=R.copy()
            for _ in range(2*j):rr=M(rr)
            near('real Jordan burn-in word equality',f(rz,rz),f(R,rr))
            ck('burn-in PSD domination',f(rz,rz)<=f(R,qz)+1e-8)
            rz=M(rz);qz=M(M(qz))
    # A joint real covariance with parallel coordinates has nontrivial off-diagonal entries;
    # scalar removal acts in each physical component, not against the global joint trace.
    a=rng.normal(size=r);a/=np.linalg.norm(a);x=np.concatenate([a,a])/np.sqrt(2);Q=np.outer(x,x)
    marg=sum(np.trace(Q[k*r:(k+1)*r,k*r:(k+1)*r]@Q[k*r:(k+1)*r,k*r:(k+1)*r]) for k in (0,1))
    near('paired component scalar versus full mixed covariance',marg,.5);near('paired component scalar versus full mixed covariance',np.trace(Q@Q),1)
def main():
    ck('frozen note sha256',sha256((root/'native_sharp_jordan_subdensity_entropy.md').read_bytes()).hexdigest()==src)
    ck('frozen true subdensity transfer sha256',sha256((root/'native_all_subdensities_casimir_mass.md').read_bytes()).hexdigest()==up)
    for N in (2,3,5):
        for r in (3,4,5,6,8):encode([sym(N) for _ in range(r)])
    for m in range(1,7):
        U=cliff(m);N=2**m;r=len(U);d=0
        for i,j in product(range(r),repeat=2):
            c=hs(U[i]@U[j]+U[j]@U[i])/N;near('exact sharp Clifford order',c,4*int(i==j));d+=c/(r*r)
        near('optimal logarithmic scale witness',d,4/r)
        if m<=3:
            p,h=encode(U);near('ideal random access on Clifford words',p,0);near('optimal r encoded in N squared',h,r)
        if m<=2:near('Clifford Gaussian Jordan entirely scalar',gauss(np.array(U)/np.sqrt(r)),4/r)
    for N in (2,3,4):
        H=hb(N)
        for d in (2,3,4):gauss(np.einsum('ij,jxy->ixy',rng.normal(size=(d,len(H)))/np.sqrt(d*len(H)),H))
    for N in (2,3,4):transfers(N)
    print('source sha256',src)
    for key in sorted(ct):print(key+':',ct[key])
    print('PASS:',sum(ct.values()),'finite checks incl. parity loss odd r, exact coherent-bit readout, sharp Clifford and scalar/non-scalar distinction.')
if __name__=='__main__':main()
