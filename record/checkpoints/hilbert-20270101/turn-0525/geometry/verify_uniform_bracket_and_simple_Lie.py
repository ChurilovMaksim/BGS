"""Finite audit of the actual finite-dimensional kernels; independent of any BGS asymptotic assumption."""
if not __debug__: raise RuntimeError("Run without -O/-OO: exact checks must not be stripped.")
import json,itertools
from fractions import Fraction as F
import numpy as np
from numpy.linalg import norm,eigvalsh,eigh,svd,det
from scipy.linalg import expm,schur
rng=np.random.default_rng(411003)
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
def ghs(d):
    q=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));return (q+q.conj().T)/np.sqrt(2*d)
def logsu(U):
    d=len(U);U=U*np.exp(-1j*np.angle(det(U))/d); t,v=schur(U,output="complex")
    w=np.angle(np.diag(t)); k=round(w.sum()/(2*np.pi));s=np.argsort(w)
    if k>0:w[s[-k:]]-=2*np.pi
    if k<0:w[s[:-k]]+=2*np.pi
    H=(v*w)@v.conj().T
    assert abs(np.trace(H))<1e-10 and np.max(np.abs(w))<=3*np.pi and norm(expm(1j*H)-U)<1e-10
    return U,H
def test_tensor(d):
    q=Hbasis(d);n=len(q);I=np.eye(d);E=np.concatenate((I[None],q))
    b=np.einsum('xij,abij->xab',q.conj(),1j*(q[:,None]@q[None,:]-q[None,:]@q[:,None]),optimize=True).real/d
    a=np.einsum('xij,abij->xab',q.conj(),q[:,None]@q[None,:]+q[None,:]@q[:,None],optimize=True).real/d
    assert abs(norm(b)**2/n**2-2-2/n)<1e-10 and abs(norm(a)**2/n**2-2+6/n)<1e-10
    F0=a/norm(a); assert norm(F0.reshape(n,-1)@F0.reshape(n,-1).T-np.eye(n)/n)<1e-10
    mul=np.einsum('xij,abij->xab',E.conj(),E[:,None]@E[None,:],optimize=True)/d
    u=haar(d);ad=np.einsum('aij,bij->ab',q.conj(),u@q@u.conj().T).real/d
    outer=np.einsum('aij,bji->ab',q.conj(),-q).real/d
    def trans(t,x):
        return np.einsum('ia,jb,kc,abc->ijk',t,t,t,x,optimize=True)
    stats=[]
    for sign,eps in itertools.product([1,-1],[0.0,.001,.04,.35,1.0]):
        K=rng.normal(size=(n,n)); K=(K-K.T)/(2*np.sqrt(n))
        t=expm(eps*K)@ad@(np.eye(n) if sign==1 else outer)
        bt=trans(t,b);aa=trans(t,a); D=norm(bt-b)**2/n**2; da=norm(aa-sign*a)**2/n**2
        if eps==0:assert D<1e-24 and da<1e-24
        assert da<200*D+1e-11
        if sign==-1:t=outer@t
        S=np.zeros((n+1,n+1));S[0,0]=1;S[1:,1:]=t
        dm=norm(trans(S,mul)-mul)**2/(n+1)**2
        assert abs(dm - n**2*(D+da)/(4*(n+1)**2))<1e-10
        basis=E.reshape(d*d,d*d).T/np.sqrt(d); K=basis@S@basis.conj().T
        rs=K.reshape(d,d,d,d).transpose(0,2,1,3).reshape(d*d,d*d)/d
        svals=svd(rs,compute_uv=False)**2; leakage=1-sum(svals**2)
        assert leakage<=dm+2e-10 and 1-max(svals)<=leakage+1e-10
        stats.append([D,da,dm])
    return stats
def embed_power(d,sign):
    Z=np.eye(d, dtype=complex); cols=[]
    for i in range(d):
        for j in range(i+1):
            if i==j:
                if sign==1:cols.append(np.kron(Z[i],Z[j]))
            else:cols.append((np.kron(Z[i],Z[j])+sign*np.kron(Z[j],Z[i]))/np.sqrt(2))
    return np.array(cols).T
def physical(d,sign):
    b=Hbasis(d);n=len(b);F0=embed_power(d,sign);N=F0.shape[1];ident=np.eye(d)
    bx=np.array([F0.conj().T@(np.kron(x,ident)+np.kron(ident,x))@F0 for x in b])
    if N==1:return []
    gram=np.einsum('aij,bij->ab',bx.conj(),bx).real/N;c2=np.trace(gram)/n
    assert norm(gram-c2*np.eye(n))<1e-10
    tx=bx/np.sqrt(c2);assert norm(np.mean(tx@tx,axis=0)-np.eye(N))<1e-8
    U,H=logsu(haar(d));W=F0.conj().T@np.kron(U,U)@F0
    assert norm(expm(1j*(F0.conj().T@(np.kron(H,ident)+np.kron(ident,H))@F0))-W)<1e-10
    st=[]
    for eps in [.001,.03,.3,1.]:
        g=expm(1j*eps*ghs(N))@W
        C=np.einsum('aij,bij->ab',tx.conj(),g@tx@g.conj().T).real/N
        le=1-norm(C)**2/n;a,s,bh=svd(C);T=a@bh
        er=np.sum(abs(g@tx@g.conj().T-np.einsum('ba,bij->aij',T,tx))**2)/(N*n)
        assert er<=2*le+1e-10 and le>=-1e-12
        st.append([le,er])
    return st
def weyl(p,k,kind):
    p=list(p)+[0]*(k-len(p)); b={'B':F(1,2),'C':F(1),'D':F(0)}[kind];r=[k-i-1+b for i in range(k)]
    q=F(1)
    for i in range(k):
        for j in range(i):
            q*=F(p[j]-p[i]+r[j]-r[i],r[j]-r[i])*F(p[j]+p[i]+r[j]+r[i],r[j]+r[i])
        if kind!='D':q*=F(p[i]+r[i],r[i])
    assert q.denominator==1
    return q.numerator
def phase_tests(d):
    n=0
    for _ in range(10):
        U,H=logsu(haar(d));w=np.linalg.eigvalsh(H)
        for t in range(1,6):
            coeffs=rng.integers(-2,3,(10,d));ys=np.array([[np.angle(np.exp(1j*(np.roll(c,j)@w))) for j in range(d)] for c in coeffs])
            assert max(abs(ys.sum(1)/(2*np.pi)-np.round(ys.sum(1)/(2*np.pi))))<1e-10
            assert abs(ys.mean())<= d*np.mean(ys**2)/(2*np.pi)+1e-11;n+=1
    return n
if __name__=="__main__":
    ts=[x for d in [3,4,5,6] for x in test_tensor(d)]
    ps=[x for d in [3,4,5,6,7] for s in [1,-1] for x in physical(d,s)]
    marks=sum(phase_tests(d) for d in range(3,14))
    patterns=[(1,),(2,),(1,1),(3,),(2,1),(1,1,1),(3,1),(2,2),(4,)]
    dims=0
    for typ,pa in itertools.product('BCD',patterns):
        a=[weyl(pa,k,typ) for k in range(6,23)];assert all(x<y for x,y in zip(a,a[1:]));dims+=len(a)
    for d in range(4,10000):
        for n in [d*(d-1)//2,d*(d+1)//2]:
            while n%41==0:n//=41
            assert n!=1
    print(json.dumps(dict(seed=411003,orthogonal_bracket_anticubic_multiplication_factor_cases=len(ts),physical_Casimir_polar_and_Haar_intertwiners=len(ps),exact_BCD_Weyl_dimensions=dims,SU_balanced_cyclic_weight_batches=marks,prime_power_degree_two_exclusions=2*(10000-4),max_cubic_to_bracket_loss_ratio=max(a/b for b,a,_ in ts if b>1e-14),max_polar_leakage_ratio=max(e/l for l,e in ps if l>1e-14)),sort_keys=True,indent=2))
