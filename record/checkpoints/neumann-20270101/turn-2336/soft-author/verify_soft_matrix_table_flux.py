"""Finite dimension-flexible checks, including d not dividing the true D0=N."""
from pathlib import Path
from hashlib import sha256
import math
import numpy as np
from scipy.linalg import block_diag, expm

base=Path(__file__).resolve().parent
proof='7f9bbe89cae0ad12b24e797c6f85f42575af6cf4a63dc6fdd1c2fbce08c423dc'
add='b19e71fc6a543f1470e5e162003b1d2e324f79a51fb99ce525a30c56d25f2c0a'
rng=np.random.default_rng(41100999)
counts={}
def ck(s,t):
    if not bool(t):raise RuntimeError(s)
    counts[s]=counts.get(s,0)+1
def near(s,a,b,eps=3e-8):ck(s,np.max(np.abs(np.asarray(a)-np.asarray(b)))<=eps)
def hs(A):return np.vdot(A,A).real
def star(A):return A.swapaxes(-1,-2).conj()
def polar(A):
    a,b,c=np.linalg.svd(A,full_matrices=False);return a@c
def haar(d):
    u,r=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))
    return u*np.exp(1j*np.angle(np.diag(r)))
def herm(d):
    out=[]
    for i in range(d):
        for j in range(i):
            c=np.sqrt(d/2);X=np.zeros((d,d),complex);X[i,j]=X[j,i]=c;out.append(X)
            X=np.zeros((d,d),complex);X[i,j]=1j*c;X[j,i]=-1j*c;out.append(X)
    for j in range(1,d):
        v=np.zeros(d);v[:j]=1;v[j]=-j;out.append(np.diag(v).astype(complex)*np.sqrt(d/(j*(j+1))))
    return np.concatenate([[np.eye(d)],out])
def unitary_basis(d):
    x=np.roll(np.eye(d,dtype=complex),1,axis=0);z=np.diag(np.exp(2j*np.pi*np.arange(d)/d))
    return np.array([np.linalg.matrix_power(x,i)@np.linalg.matrix_power(z,j) for i in range(d) for j in range(d)])
def randherm(n):
    A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return (A+A.conj().T)/np.sqrt(4*n)
def ident_chart(d,k,N,theta=0.,spike=False):
    B=herm(d);D=d*k; Y=[]
    for X in B[1:]:
        f=np.zeros((N,N),complex)
        if spike:f[:d,:d]=X
        else:f[:min(N,D),:min(N,D)]=np.kron(X,np.eye(k))[:min(N,D),:min(N,D)]
        if theta:f+=theta*randherm(N)
        f-=np.trace(f).real*np.eye(N)/N;Y.append(f)
    Y=np.array(Y);G=np.einsum('iab,jba->ij',Y,Y).real/N
    w,v=np.linalg.eigh(G);ck('real-frame full rank',min(w)>1e-8)
    Y=np.einsum('ij,jab->iab',(v*w**-.5)@v.T,Y)
    h=haar(N)
    C=np.concatenate([[np.eye(N)],h@Y@h.conj().T]);return B,C
def coeff(B,X):
    return np.einsum('kij,...ji->...k',B,X,optimize=True)/B.shape[-1]
def lin(B,C,X):return np.einsum('...k,kij->...ij',coeff(B,X),C,optimize=True)
def nstat(X,N,U):return hs(X)/(N*len(U))
def round_chart(d,k,N,theta,spike=False):
    B,C=ident_chart(d,k,N,theta,spike);U=unitary_basis(d);n=len(U);SU=lin(B,C,U); eye=np.eye(N)
    near('unital and exact tracial HS',coeff(C,C),np.eye(n));near('unital and exact tracial HS',C[0],eye)
    near('adjoints for actual soft chart',lin(B,C,star(U)),star(SU))
    prod=U[:,None]@U[None,:]
    mu=hs(lin(B,C,prod)-SU[:,None]@SU[None,:])/(N*n*n)
    K=np.mean(SU@star(SU),axis=0);near('both physical moments',K,np.mean(star(SU)@SU,axis=0))
    val,V=np.linalg.eigh(K);ck('scalar row floor K',val[0]>=1/(d*d)-1e-8)
    root=(V*np.sqrt(val))@V.conj().T;hh=hs(root-eye)/N
    near('Hellinger trace identity',hh,2*(1-np.trace(root).real/N))
    # Coefficient representation: first coordinate left regular d, second dim dN.
    matunits=np.eye(n).reshape(d,d,d,d);A=lin(B,C,matunits);T=star(A).reshape(d*d*N,N)/np.sqrt(d)
    near('true Stinespring Gram',T.conj().T@T,K)
    pi=np.array([np.kron(X,np.eye(d*N)) for X in U])
    J=polar(T);near('polar J is isometry',star(J)@J,eye)
    near('polar Hellinger squared',hs(T-J)/N,hh);near('T=J sqrt K',J@root,T)
    near('true independent group defect',nstat(pi@T-T@SU,N,U),mu)
    pj=pi@J;leak=nstat(pj-J@(star(J)@pj),N,U)
    ck('no-high-K projection bound',leak<=2*(mu+hh)+1e-8)
    Jarr=J.reshape(d,d*N,N);av=np.einsum('ika,ija->kj',Jarr,Jarr.conj())/d
    ev,E=np.linalg.eigh(av);ck('Haar conditional expectation order',min(ev)>-1e-9 and max(ev)<1+1e-9)
    near('conditional expectation variance',d*np.sum(ev*(1-ev))/N,leak)
    keep=ev>=.5;krec=sum(keep);D=d*krec
    Qbasis=np.kron(np.eye(d),E[:,keep]);qp=Qbasis.conj().T@J
    alpha=(N+D-2*hs(qp))/N
    ck('invariant spectral rank repair',alpha<=2*leak+1e-9 and abs(D-N)/N<=alpha+1e-9)
    if D: W=polar(qp)
    else: W=np.zeros((0,N),complex)
    ck('two-sided polar squared cost',hs(J-Qbasis@W)/N<=2*alpha+1e-8)
    if D>=N:near('D larger true initial isometry',star(W)@W,eye)
    elif D:near('D smaller true final coisometry',W@star(W),np.eye(D))
    Dinv=(V*(1/np.maximum(np.sqrt(val),.5)))@V.conj().T
    Linv=Dinv@star(J)
    ck('clipped inverse norm',np.linalg.norm(Linv,2)<=2+1e-9)
    ck('clipped inverse no lower gap',hs(Linv-star(J))/N<=4*hh+1e-9)
    ck('low-eigenvalue weighted truncation',nstat((eye-Linv@T)@SU,N,U)<=hh+1e-9)
    jerr=nstat(SU-star(J)@pi@J,N,U);ck('recover compressed group',jerr<=4*(9*hh+4*mu)+1e-9)
    RP=np.array([np.kron(X,np.eye(krec)) for X in U])
    FU=star(W)@RP@W
    ck('compressed table dimension free',nstat(SU-FU,N,U)<=200*(mu+hh)+1e-8)
    ck('compressed matrices are contractions',max(np.linalg.norm(x,2) for x in FU)<=1+1e-8)
    err=nstat(RP-W@SU@star(W),N,U)
    ck('true reverse compression',err<=600*(mu+hh)+1e-8)
    if not D:return D,mu,hh,val[-1]
    pw=star(W)@W
    for _ in range(2):
        G=haar(N);gu=G@SU@star(G);cc=coeff(C,gu);CU=np.einsum('ak,kij->aij',cc,B)
        z=nstat(gu-lin(B,C,CU),N,U)
        O=coeff(C,G@C@star(G)).T
        near('actual compression z',z,1-hs(O)/n)
        ck('moment Hellinger controlled by soft plane',hs(G@root@star(G)-root)/N<=4*z+1e-8)
        contracted=np.array([np.kron(X,np.eye(krec)) for X in CU])-W@lin(B,C,CU)@star(W)
        ck('matrix covariance contraction',nstat(contracted,N,U)<=err+1e-8)
        if D>=N:
            gg=G;gprime=W@G@star(W)+np.eye(D)-W@star(W)
        else:
            un=np.linalg.eigh(pw)[1][:,:N-D]; ww=np.column_stack([star(W),un])
            gprime=polar(W@G@star(W));gg=ww@block_diag(gprime,polar(star(un)@G@un))@star(ww)
            ck('physical block polar transfer',hs(gg-G)/N<=8*(N-D)/N+1e-8)
        near('fixed-chart intertwines padded true label',gprime@W,W@gg)
        near('fixed-chart physical unitarity',star(gprime)@gprime,np.eye(D))
        X=gprime@RP@star(gprime);X0=np.trace(X.reshape(n,d,krec,d,krec),axis1=2,axis2=4)/krec
        f=nstat(X-np.array([np.kron(t,np.eye(krec)) for t in X0]),D,U)
        a,s,vt=np.linalg.svd(gprime.reshape(d,krec,d,krec).transpose(0,2,1,3).reshape(d*d,krec*krec),full_matrices=False)
        near('virtual Schmidt purity',f,1-np.sum((s/np.sqrt(D))**4))
        prod=np.kron(polar(a[:,0].reshape(d,d)),polar(vt[0].reshape(krec,krec)))
        ck('two-factor virtual polar',hs(prod-gprime)/D<=4*f+1e-8)
        ck('lift physical tracial leakage',f<=(4000*(mu+hh+z)*N/D+1e-8))
    return D,mu,hh,val[-1]
def main():
    ck('bind exact source pair',sha256((base/'native_soft_matrix_table_flux.md').read_bytes()).hexdigest()==proof)
    ck('bind exact source pair',sha256((base/'soft_table_moment_floor_addendum.md').read_bytes()).hexdigest()==add)
    signs=set();high=0.; records=[]
    for d,k in [(2,3),(2,5),(3,3),(3,5),(4,3)]:
        for missing in [-1,0,1]:
            for theta in [0,.03,.17]:
                N=d*k+missing;D,m,h,top=round_chart(d,k,N,theta);high=max(high,top)
                ck('true virtual dimension recovered',D==(d*k-2 if d==2 and missing==-1 else d*k))
                if d==2 and missing==-1:ck('rounded multiplicity need not equal planted one',D!=d*k and abs(D-N)==1)
                if theta==0 and missing==0:near('exact table zero costs',m+h,0)
                if theta==0 and missing!=0:ck('nondivisible soft physical table',m>1e-6 and N%d!=0)
                signs.add(np.sign(D-N));records.append((d,N,D,round(m,5),round(h,5)))
    ck('both signs and exact dimension occur',signs=={-1,0,1})
    for d,N in [(2,28),(3,33),(3,47)]:
        D,m,h,top=round_chart(d,2,N,0,True);high=max(high,top)
        ck('large physical variance actual chart',top>8)
    # Analytic exact block-scaled isometric tables of arbitrary multiplicity.
    # Good and bad amplitudes have mean square 1; directly evaluate the two-point K law.
    ratios=[]
    for d in [2,3,4,8]:
        for k in [10**4,10**6,10**8,10**10]:
            f=1/k;a=k**.18;b=(1-f*a*a)/(1-f);r=d*d-1
            L=np.array([(1+r*b)/d**2,(1+r*a*a)/d**2]);wt=np.array([1-f,f])
            H=wt@(np.sqrt(L)-1)**2;raw=wt@(L*(np.sqrt(L)-1)**2);Lclip=np.minimum(1,2*np.sqrt(L))
            near('multiscale trace one',wt@L,1)
            ck('bounded inverse weighted control',wt@(L*(1-Lclip)**2)<=H+1e-15)
            ck('untruncated product whitening is not Hellinger controlled',raw/H>10)
            ratios.append(raw/H)
    # Padding index is the *original* trace of commutator angles, not the virtual dimension/wavelength.
    for N in [11,17,29,41]:
        u=unitary_basis(N);A=u[1];B=u[N]
        for m in range(1,(N-1)//3+1):
            C=A@np.linalg.matrix_power(B,m)@star(A)@star(np.linalg.matrix_power(B,m))
            idx=int(round(np.angle(np.linalg.eigvals(C)).sum()/(2*np.pi)))
            ck('physical model clock index',abs(idx)==m)
            for extra in [1,2,5]:
                P=block_diag(C,np.eye(extra))
                near('padded index identical to true index',np.angle(np.linalg.eigvals(P)).sum()/(2*np.pi),idx)
                ck('padded denominator mutation differs',abs(idx*(N+extra)/N-idx)>.001)
    # Exact balanced two-integer counting, including signs, mixed physical dimensions and wrap edges.
    for d in range(10,32):
        for k in range(11,28,2):
            D=d*k
            for b in [-3,0,4]:
                N=D+b; e=round(.02*N); q=2
                good=set(); pairs=0
                for a in range(-d//2,d//2+1):
                    for c in range(-k//2,k//2+1):
                        if not a or not c or (a*a*N)>d*d*e or (c*c*N)>k*k*e:continue
                        pairs+=1;s=k*a+d*c
                        good.update(m for m in range(1,10) if min(abs(m-s),abs(-m-s))<=q)
                ck('nonzero pair count both dimension signs',pairs*N<=4*D*e)
                ck('signed clock interval counting',len(good)<=2*(2*q+1)*pairs)
    print('source sha256',proof,'addendum',add)
    for tag in sorted(counts):print(f'{tag}: {counts[tag]}')
    print('pinned recovered (d,N,D,table error,Hellinger) examples:',records[0],records[3],records[6],records[-1])
    print(f'PASS: {sum(counts.values())} finite controls; max physical second moment {high:.6f}; untruncated-weight/Hellinger ratio up to {max(ratios):.2f}.')
if __name__=='__main__':main()
