"""Finite author checks, including flat Lie-only failure and exact nonflat algebra."""
from pathlib import Path
from hashlib import sha256
import math
import numpy as np
from scipy.linalg import block_diag,expm
source='58bed6437ea73aeb3cd500eb7cd066fee13276f4a502b69855e9cd235a5533e3'
root=Path(__file__).resolve().parent
rng=np.random.default_rng(41100401);cnt={}
def ck(s,t):
    if not bool(t):raise RuntimeError(s)
    cnt[s]=cnt.get(s,0)+1
def near(s,x,y,t=5e-8):ck(s,np.max(np.abs(np.asarray(x)-np.asarray(y)))<=t)
def hs(X):return np.vdot(X,X).real
def star(X):return X.swapaxes(-1,-2).conj()
def hb(d):
    B=[np.eye(d,dtype=complex)]
    for i in range(d):
        for j in range(i):
            x=np.zeros((d,d),complex);x[i,j]=x[j,i]=np.sqrt(d/2);B.append(x)
            x=np.zeros((d,d),complex);x[i,j]=1j*np.sqrt(d/2);x[j,i]=-x[i,j];B.append(x)
    for j in range(1,d):
        v=np.zeros(d);v[:j]=1;v[j]=-j;B.append((np.diag(v)*np.sqrt(d/(j*(j+1)))).astype(complex))
    return np.array(B)
def orthspan(A):
    N=A.shape[-1];eye=np.eye(N);L=[]
    for a in list(A):
        a=a.astype(complex).copy();a-=np.trace(a)*eye/N
        for b in L:a-=np.vdot(b,a)*b/N
        a=(a+star(a))/2
        if hs(a)>1e-14:L.append(a*np.sqrt(N/hs(a)))
    return np.array([eye]+L)
def perturb(B,t):
    if not t:return B
    N=B.shape[-1];A=[]
    for a in B[1:]:
        g=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));A.append(a+t*(g+star(g))/np.sqrt(4*N))
    return orthspan(np.array(A))
def spin(N):
    l=(N-1)/2;m=np.arange(N)-l
    e=np.diag(np.sqrt((l-m[:-1])*(l+m[:-1]+1)),k=-1)
    return orthspan(np.array([(e+e.T)/2,(e-e.T)/(2j),np.diag(m)]))
def cov(B):
    N=B.shape[-1];V=B.reshape(-1,N*N).T/np.sqrt(N);return V, V@star(V)
def posroot(A):
    e,v=np.linalg.eigh((A+star(A))/2);return (v*np.sqrt(np.maximum(0,e)))@star(v)
def solve(B,tag):
    n=len(B);N=B.shape[-1];I=np.eye(N);I2=np.eye(N*N);F=hb(N);V,P=cov(B);S=N*N/n
    near('unknown original orthonormal plane',star(V)@V,np.eye(n))
    K=np.mean(B@B,axis=0);k=np.linalg.eigvalsh(K)[-1];H=K-I;t=hs(H)/N
    E=sum(np.kron(x,x.conj()) for x in B)/n
    LK=np.kron(K,I);RK=np.kron(I,K.T);lap=(LK+RK)/2-E
    ck('true commutator Dirichlet form positive',np.linalg.eigvalsh(lap)[0]>-1e-9)
    M1=P/n;BB=B[:,None]@B[None,:];T=BB.reshape(n*n,-1).T/(n*np.sqrt(N));M=T@star(T);G=star(T)@T
    eps=np.trace((I2-P)@M).real; beta=2*eps+k*t
    near('product trace equals nonflat moment',np.trace(M),1+t)
    ck('physical input ordering bound',np.linalg.eigvalsh(LK/n-M)[0]>-1e-9)
    ck('physical input ordering bound',np.linalg.eigvalsh(RK/n-M)[0]>-1e-9)
    EH=np.mean(B@H@B,axis=0)
    ck('first order cancellation exactly',n*hs(M-M1)<=2*eps+np.trace(H@EH).real/N+1e-9)
    near('Choi to Liouville exact scale',hs(E@E-E)/S,n*hs(M-M1))
    near('unital and exact second trace',np.trace(E),S);near('unital and exact second trace',np.trace(E@E),S)
    near('actual third trace',np.trace(E@E@E)/S,1+t-eps)
    near('corrected Dirichlet cancellation',np.trace(E@E@lap)/S,eps)
    row=sum((E@f.reshape(-1)).reshape(N,N)@star((E@f.reshape(-1)).reshape(N,N)) for f in F)
    near('row E squared exact',row,S*K)
    Vfull,_=cov(F);ev,Z=np.linalg.eigh((star(Vfull)@E@Vfull).real);keep=ev>=.5
    C=np.einsum('am,aij->mij',Z[:,keep],F);m=len(C);W,Q=cov(C)
    ck('Hermite rank without root error',abs(m/S-1)<=12*beta+1e-8)
    ck('dual covariance Hilbert projection',hs(Q-E)/S<=4*beta+1e-8)
    ck('dual projector positive order',np.linalg.eigvalsh(4*E@E-Q)[0]>-1e-8)
    KW=np.mean(C@C,axis=0);ck('dual physical variance',np.linalg.eigvalsh(4*S/m*K-KW)[0]>-1e-8)
    comm=B[:,None]@C[None,:]-C[None,:]@B[:,None]
    en=hs(comm)/(n*m*N);near('dual commutation actual and spectral',en,2*np.trace(Q@lap).real/m)
    ck('linear dual commutator floor',en<=8*S*eps/m+1e-8)
    tC=(C[:,None]@C[None,:]).reshape(m*m,-1).T/(m*np.sqrt(N));epsW=hs((I2-Q)@tC)
    ck('dual product mean closure',epsW<=512*max(1,(S/m)**2)*k*k*(eps+t)+1e-8)
    q=n*G;e,U=np.linalg.eigh(q);p=U[:,e>=.5]@star(U[:,e>=.5]);rank=int(sum(e>=.5))
    ck('local rank comparison',abs(rank-n)<=4*n*beta+1e-8)
    ck('low eigenvalue actual mass',np.maximum(0,e[e<.5]).sum()<=n*(eps+2*beta)+1e-8)
    c=np.array([((float(x>=.5)-x)**2/x if x>1e-12 else 0) for x in e])
    ck('weighted marginal Cauchy sum',np.sum(c)<=5*n*beta+1e-8)
    marg=[]
    for ax in [(0,2),(1,3)]:
        def ptr(X):return np.trace(X.reshape(n,n,n,n),axis1=ax[0],axis2=ax[1])
        q0=ptr(q);p0=ptr(p);marg.append(p0)
        ck('partial trace of q',np.linalg.eigvalsh(k*np.eye(n)-q0)[0]>-1e-8)
        ck('partial trace of q',hs(q0-np.eye(n))<=n*k*t+1e-8)
        ck('rounded marginal order',np.linalg.eigvalsh(2*q0-p0)[0]>-1e-8)
        ck('weighted partial trace CS',hs(p0-q0)<=k*np.sum(c)+1e-8)
        near('rounded marginal mean is true rank',np.trace(p0),rank)
    P3=np.kron(p,np.eye(n));Q3=np.kron(np.eye(n),p)
    near('intrinsic adjacent overlap',np.trace(P3@Q3),np.trace(marg[0]@marg[1]))
    triples=(BB[:,:,None]@B[None,None]).reshape(n**3,-1).T/(n**1.5*np.sqrt(N))
    M3=triples@star(triples)
    ev3,Z3=np.linalg.eigh(n*M3);good=ev3>=.5
    ZR=np.sqrt(n)*star(triples)@Z3[:,good]/np.sqrt(ev3[good])
    rank3=sum(good);near('actual triple certificate',star(ZR)@ZR,np.eye(rank3))
    ck('triple product Hilbert error',n*hs(M3-M1)<=(1+k)**2*beta+1e-8)
    ck('true triple rank cost',abs(rank3-n)<=4*n*(1+k)**2*beta+1e-8)
    I3=np.eye(n**3);l1=hs((I3-P3)@ZR);l2=hs((I3-Q3)@ZR)
    ck('one triple supports both pairs',max(l1,l2)<=2*k*np.maximum(0,e[e<.5]).sum()+1e-8)
    a=P3@Q3@P3;near('adjacent commutator trace',hs(P3@Q3-Q3@P3),2*np.trace(P3@Q3).real-2*hs(a))
    ck('no ambient-dimension penalty',hs(P3@Q3-Q3@P3)<=180*n*(1+k)**2*beta+1e-8)
    if t<1e-10:
        near('true flat one-site marginals',np.trace(q.reshape(n,n,n,n),axis1=0,axis2=2),np.eye(n))
        # Two independent calculations of the unitarily generated covariance semigroup.
        L=np.array([np.kron(b,I) for b in B])
        Zgen=sum(np.kron(l,l.conj()) for l in L)/n-np.eye(N**4)
        vI=I.reshape(-1)/np.sqrt(N);M0=np.outer(vI,vI).astype(complex)
        for tt in [.25,2.2,5.1]:
            Y=(expm(tt*Zgen)@M0.reshape(-1)).reshape(N*N,N*N);mk=M0.copy()
            y2=np.exp(-tt)*mk;w=np.exp(-tt)
            for j in range(1,51):
                mk=np.mean(L@mk@star(L),axis=0);w*=tt/j;y2+=w*mk
                ck('each product escape and cap',np.trace((I2-P)@mk).real<=(j-1)**2*eps+1e-8 and np.linalg.eigvalsh(I2/n-mk)[0]>-1e-8)
            near('Brownian covariance independent semigroup',Y,y2)
            near('Brownian physical unitary row',np.trace(Y),1)
            ck('Brownian square root physical frame',hs(posroot(Y)-P/np.sqrt(n))<=2*(np.exp(-tt)+(tt*tt+tt)*eps)+1e-8)
    Lie=1j*(BB-BB.transpose(1,0,2,3));lexit=hs((I2-P)@Lie.reshape(n*n,-1).T)/(N*n*n)
    if tag=='spin':ck('flat exact Lie does not imply associative closure',lexit<1e-9 and eps>.1 and t<1e-9)
    if tag=='unbalanced':ck('exact algebra may have nonflat moment',eps<1e-9 and t>.1 and hs(E@E-E)>.1)
    return n,N,eps,t,rank,hs(P3@Q3-Q3@P3)
def main():
    ck('frozen note sha',sha256((root/'table_free_duality_and_markov_projection.md').read_bytes()).hexdigest()==source)
    K2=hb(2);profiles=[]
    for N in [4,6]:
        B=np.array([np.kron(x,np.eye(N//2)) for x in K2]);profiles.append((B,'factor'))
        for dx in [.005,.045,.18,.57]:profiles.append((perturb(B,dx),'perturb'))
    profiles.extend([(spin(3),'spin'),(spin(4),'spin')])
    ub=orthspan(np.array([block_diag(x,np.zeros((2,2))) for x in K2]));profiles.extend([(ub,'unbalanced'),(perturb(ub,.17),'perturb')])
    Z=np.diag([1.,-1]);X=np.array([[0,1.],[1,0]]);p=orthspan(np.array([np.kron(X,np.eye(2)),np.kron(Z,np.eye(2)),np.kron(np.eye(2),X)]));profiles.append((p,'pauli'))
    rec=[solve(B,t) for B,t in profiles]
    # Hermite scalar inequality includes negative eigenvalues and >1; not a positive-contraction-only proof.
    for x in np.linspace(-9,9,1801):
        ind=float(x>=.5);z=x*x*(1-x)**2
        ck('Hermite all real signs',abs(ind-(3*x*x-2*x**3))<=8*z+1e-10)
    print('source sha256',source)
    for k0 in sorted(cnt):print(f'{k0}: {cnt[k0]}')
    print('table-unknown examples (n,N,eps,t,local rank,adjacent F^2):',[(n,N,round(e,8),round(t,8),r,round(h,8)) for n,N,e,t,r,h in rec[1:4]])
    print('PASS:',sum(cnt.values()),'finite controls, including two flat Lie-nonassociative negatives and an exact nonflat algebra.')
if __name__=='__main__':main()
