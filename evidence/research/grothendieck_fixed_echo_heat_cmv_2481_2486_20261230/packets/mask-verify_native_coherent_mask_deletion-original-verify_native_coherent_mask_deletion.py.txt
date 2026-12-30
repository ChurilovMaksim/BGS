#!/usr/bin/env python3
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
import numpy as np,itertools as it,math,json,argparse,sys
def req(b,t):
    if not b:raise RuntimeError(t)
def weyl(n,k,l):
    j=np.arange(n);A=np.zeros((n,n),complex);A[j,(j+l)%n]=np.exp(2j*np.pi*k*(j+l/2)/n);return A
def setup(n):
    j=np.arange(n);h=sum(np.exp(-np.pi*(j+n*a)**2/n) for a in range(-8,9));h=h/np.linalg.norm(h)
    ds=list(it.product(range(-(n-1)//2,(n-1)//2+1),repeat=2))
    W=np.array([weyl(n,*d) for d in ds]);v=W@h;P=np.einsum('xi,xj->xij',v,v.conj())
    w=np.array([sum(np.exp(-np.pi*((d[0]+n*a)**2+(d[1]+n*b)**2)/n) for a,b in it.product(range(-5,6),repeat=2)) for d in ds])
    return ds,W,v,P,w
def frame(n,bad=False):
    ds,W,v,P,w=setup(n);c=np.einsum('i,xij,j->x',v[len(v)//2].conj(),W,v[len(v)//2])
    req(np.max(abs(P.sum(axis=0)-(np.eye(n) if bad else n*np.eye(n))))<1e-10,'coherent resolution normalization')
    J=np.einsum('vij,xij->vx',W.conj(),P)/n;E=J@J.conj().T
    req(np.max(abs(E-np.diag(abs(c)**2)))<1e-10,'coherent frame Weyl diagonal')
    req(np.max(abs(c)**2/w)<10,'Gaussian frame domination')
    d=np.array(ds);omega=d[:,0,None]*d[None,:,1]-d[:,1,None]*d[None,:,0]
    ft=np.exp(2j*np.pi*omega/n)@w
    req(np.max(abs(ft-n*w))<1e-10,'self-dual Gaussian sum')
    return ds,W,v,P,w,E
def trial(n,rng,actual=False):
    ds,W,v,P,w,E=frame(n)
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U=np.linalg.qr(X)[0]
    # direct spectral decomposition via generic unitary with orthonormal eigenbasis
    if actual:
        from pathlib import Path
        sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'signed-coproduct-recovered'))
        from verify_native_signed_difference_level_coproduct import bare,symmat,symbol
        from scipy.linalg import expm,schur
        U=np.exp(2j*np.pi*(3*n-1)/8)*expm(1j*.002*n*symmat(n,symbol()).toarray())@bare(n)
        Tm,U0=schur(U,output='complex');th=np.angle(np.diag(Tm))
        req(np.max(abs(U-U0@np.diag(np.exp(1j*th))@U0.conj().T))<1e-10,'actual nonliteral Schur spectrum')
    else:
        th=np.sort(rng.uniform(-np.pi,np.pi,n));U0=U.copy();U=U0@np.diag(np.exp(1j*th))@U0.conj().T
    eps=0.
    H=4;T=2*H+2;J=np.arange(-H,H+1)
    Kmask=np.eye(n*n,dtype=bool)|np.roll(np.eye(n*n,dtype=bool),1,axis=1)
    # Exact transition domination per spectral pair and the Fejer support inequality.
    weights=abs(v.conj()@U0)**2
    Pspec=np.einsum('ia,ja->aij',U0,U0.conj())
    for i,j in it.product(range(n),repeat=2):
        c=weights[:,i]*weights[:,j]
        lhs=0.
        for x,y in np.argwhere(Kmask):
            lhs+=abs(np.trace(P[x]@Pspec[i]@P[y]@Pspec[j]))
        req(lhs<=2*c.sum()+1e-10,'degree spectral measure domination')
    mu=np.einsum('xi,xj->ij',weights,weights)
    ang=th[:,None]-th[None,:];F=abs(np.sum(np.exp(1j*ang[:,:,None]*np.arange(T)),axis=2))**2/T
    summed=0.
    for j in J:
        Up=np.linalg.matrix_power(U,int(j));q=np.einsum('xi,ij,xj->x',v.conj(),Up,v)
        V=np.einsum('aij,jk->aik',W,Up.conj().T)
        Q=np.einsum('aij,bij->ab',W.conj(),np.einsum('ij,bjk->bik',Up,V))/n
        ee=abs(np.trace(E@Q)-sum(abs(q)**2)/n);eps=max(eps,float(ee))
        p=v.conj()@Up@v.T;summed+=np.sum(abs(p[Kmask])**2)
    req(summed<=4*np.sum(F*mu)+1e-9,'masked positive Fejer')
    a=np.einsum('xij,ji->x',P,U.conj().T)/n
    A=(P@U.conj().T-a[:,None,None]*np.eye(n))/n
    req(np.max(abs(A.sum(axis=0)-(U.conj().T-np.trace(U.conj().T)/n*np.eye(n))))<1e-10,'traceless frame sum')
    req(np.sum(abs(A)**2)/n<=1/n+1e-10,'frame norm sum')
    m=5;k=m+1;z=np.trace(np.linalg.matrix_power(U,k))/n
    zx=np.einsum('ij,xji->x',np.linalg.matrix_power(U,k),A)/n
    rhs=(np.einsum('xij,ji->x',P,np.linalg.matrix_power(U,m))-n*a*z)/n**2
    req(np.max(abs(zx-rhs))<1e-10,'rank-one insertion normalization')
    for j in (-3,1,4):
        Up=np.linalg.matrix_power(U,j);V=np.einsum('ij,xjk,kl->xil',Up,A,Up.conj().T)
        inner=np.einsum('xij,yij->xy',A.conj(),V)/n
        tr=abs(v.conj()@Up@v.T)**2/n**3-a.conj()[:,None]*a[None,:]/n**2
        req(np.max(abs(inner-tr))<1e-10,'Dirichlet insertion normalization')
    req(eps<1e-10,'coherent trace Fourier identity')
    return eps
def run():
    rng=np.random.default_rng(1168);data=[]
    for n in (3,5,7,9,13):data.append(dict(n=n,coherent_trace_error=trial(n,rng)))
    data.append(dict(n=7,actual_NONLITERAL_tau=.002,coherent_trace_error=trial(7,rng,True)))
    print(json.dumps(dict(cases=data,scope='arbitrary explicit finite U checks of exact frame/operator/mask normalization; actual asymptotic analytic G1 and Egorov not finite asserted'),sort_keys=True))
def adverse(x):
    if x=='resolution':frame(5,True)
    elif x=='pointwise':
        U=np.array([[0,1],[1,0]]);req(abs(U[0,1])**2<=(abs(U[0,0])**2+abs(U[1,1])**2)/2,'false pointwise transition domination')
    elif x=='rank':
        n=5;req(n*n*(1/n**2)<=1/n,'false unscaled HS norm')
    else:raise RuntimeError('unknown adverse')
    raise RuntimeError('adverse unexpectedly survived')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--adverse',choices=('resolution','pointwise','rank'));a=p.parse_args()
    adverse(a.adverse) if a.adverse else run()
