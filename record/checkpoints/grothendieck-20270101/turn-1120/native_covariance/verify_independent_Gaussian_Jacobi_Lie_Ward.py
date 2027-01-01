"""Finite exact-sum Gaussian Wick/Jacobi and Ward controls; no native mixing claim."""
if not __debug__:
    raise RuntimeError("refuse optimized mode")
import numpy as np, json
from pathlib import Path
rng=np.random.default_rng(1284)
def adj(a):return a.conj().T
def comm(a,b):return a@b-b@a
def hs2(a):return float(np.linalg.norm(a,'fro')**2/a.shape[0])
def tr(a):return np.trace(a)/a.shape[0]
def randherm(n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));a=(a+adj(a))/2
    a-=tr(a)*np.eye(n)
    return a/np.sqrt(hs2(a))
def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def expi(a,s):
    l,u=np.linalg.eigh(a);return (u*np.exp(1j*s*l)[None,:])@adj(u)
def J(a):
    n=len(a);i=np.eye(n)
    return np.kron(np.kron(np.kron(a,i),i),i)+np.kron(np.kron(np.kron(i,a),i),i)-np.kron(np.kron(np.kron(i,i),a.conj()),i)-np.kron(np.kron(np.kron(i,i),i),a.conj())
def vv(alist,weights,g):
    v0=sum(w*u*hs2(comm(a,b)) for a,w in zip(alist,weights) for b,u in zip(alist,weights))
    vg=sum(w*u*hs2(comm(a,g@b@adj(g))) for a,w in zip(alist,weights) for b,u in zip(alist,weights))
    K=sum(w*comm(a,g@a@adj(g)) for a,w in zip(alist,weights))
    cross=sum(w*u*np.vdot(comm(a,g@b@adj(g)),comm(b,g@a@adj(g))).real/len(g) for a,w in zip(alist,weights) for b,u in zip(alist,weights))
    wick=hs2(K)+vg+cross
    return v0,vg,hs2(K),cross,wick
settings=[]
for n in (2,3,5,9):
    for _ in range(5):
        alist=[randherm(n) for _ in range(4+3*_)]
        weights=rng.random(len(alist));weights/=sum(weights)
        g=unitary(n)
        v0,vg,k2,cross,wick=vv(alist,weights,g)
        a,b,c,d=[randherm(n) for j in range(4)]
        jacobi=abs(tr(comm(a,b)@comm(c,d))-tr(comm(a,c)@comm(b,d))+tr(comm(a,d)@comm(b,c)))
        assert jacobi<1e-12
        assert k2<=v0+vg+1e-12
        assert wick<=v0+3*vg+1e-12
        assert wick>=-1e-12
        settings.append(dict(N=n,support=len(alist),Jacobi_error=float(jacobi),K2=k2,v0=v0,vg=vg,wick=float(wick)))
x=np.array([[0,1],[1,0]],complex);y=np.array([[0,-1j],[1j,0]],complex);z=np.diag([1.,-1.])
g=expi(z,-np.pi/4)
v0,vg,k2,cross,wick=vv([x,y],[.5,.5],g)
adverse=dict(v0=v0,vg=vg,K2=k2,wick=float(wick),no_coherent_Wick_claim=2*vg)
assert abs(k2-(v0+vg))<1e-12
assert wick>2*vg+1e-12

ward=[]
for n in (2,3):
    a0=randherm(n); q=np.arange(n);S=np.roll(np.eye(n),1,axis=0);W=np.diag(np.exp(2j*np.pi*q/n))
    alist=[]
    for a in range(n):
        for b in range(n):
            u=np.linalg.matrix_power(S,a)@np.linalg.matrix_power(W,b)
            alist.append(u@a0@adj(u))
    p=1/len(alist);moment=sum(p*a@a for a in alist)
    assert np.linalg.norm(moment-np.eye(n))<1e-12
    jlist=[J(a) for a in alist]
    M=sum(p*j@j for j in jlist)
    assert np.linalg.eigvalsh(M)[-1]<=16+1e-11
    # Ward vanishes on exact pairing, add small perturbation.
    singlet=np.zeros((n,n,n,n),complex)
    for a in range(n):
        for b in range(n):
            singlet[a,b,a,b]=1/n
    psi=singlet.ravel()+1e-5*(rng.normal(size=n**4)+1j*rng.normal(size=n**4))
    psi/=np.linalg.norm(psi)
    e=float(np.vdot(psi,M@psi).real)
    g=unitary(n);R=np.kron(np.kron(np.kron(g,g),g.conj()),g.conj())
    d=float(np.linalg.norm((R-np.eye(n**4))@psi)**2)
    brot=[g@b@adj(g) for b in alist]
    jrot=[J(b) for b in brot]
    erot=sum(p*np.linalg.norm(j@psi)**2 for j in jrot)
    ec=0.;cm=np.zeros((n,n),complex);worst_lie=0.
    for a,ja in zip(alist,jlist):
        for b,jb in zip(brot,jrot):
            C=1j*comm(a,b);jc=J(C)
            worst_lie=max(worst_lie,float(np.linalg.norm(jc-1j*comm(ja,jb))))
            ec+=p*p*np.linalg.norm(jc@psi)**2
            cm+=p*p*C@C
    assert worst_lie<1e-10
    assert erot<=2*e+32*d+1e-12
    assert ec<=32*(e+erot)+1e-12
    assert np.linalg.eigvalsh(cm)[-1]<=4+1e-11
    for s in (.01,.1,.4):
        es=0.
        for a in alist:
            for sign in (-1,1):
                u=expi(a,sign*s)
                R=np.kron(np.kron(np.kron(u,u),u.conj()),u.conj())
                v=adj(R)@psi
                es+=.5*p*np.vdot(v,M@v).real
        assert es <= (1+48*s*s)*e+1e-12
        ward.append(dict(N=n,s=s,e=e,g_defect=d,e_rot=erot,e_bracket=ec,e_sym=float(es),growth_ratio=float(es/e),Lie_identity_error=worst_lie))
out={'scope':'Finite algebra and toy exact-one-design, no native covariance-rank claim','settings':settings,'adverse_coherent_Wick':adverse,'ward':ward,'status':'PASS'}
Path(__file__).with_name('independent_Gaussian_Jacobi_Lie_Ward_finite.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','settings':len(settings),'adverse':adverse,'ward':ward},indent=2))
