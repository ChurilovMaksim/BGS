"""Finite conditional identities for all-algebra obstruction; not a native survivor simulation."""
from collections import Counter
import itertools, json, math
import numpy as np
from scipy.linalg import expm
if not __debug__: raise RuntimeError("unoptimized verification required")
rng=np.random.default_rng(2027010145);ct=Counter();worst=0.;wc=0.
def ck(v,k):
    if not v: raise AssertionError(k)
    ct[k]+=1
def adj(x):return x.conj().T
def haar(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q*np.exp(-1j*np.angle(r.diagonal()))
def alg(dims):
    n=sum(d*t for d,t in dims);ret=[]; off=0
    for d,t in dims:
        for i,j in itertools.product(range(d),repeat=2):
            E=np.zeros((n,n),complex);E[off+i*t:off+(i+1)*t,off+j*t:off+(j+1)*t]=np.eye(t)/math.sqrt(t);ret.append(E)
        off+=d*t
    return np.array(ret)
def purity(V,di,ti,dj,tj):
    H=V.reshape(di,ti,dj,tj).transpose(0,2,1,3).reshape(di*dj,ti*tj);e=np.linalg.svd(H,compute_uv=False)**2;mass=e.sum();return mass, (e@e/(mass*mass) if mass else 0)
for dims in [[(2,2),(1,3)],[(3,1),(2,2),(1,1)],[(1,2)]*4,[(2,2)]*3,[(2,3)],[(3,2),(1,1)],[(1,1)]*9]:
    el=alg(dims);n=el.shape[1];r=len(el);ns=np.array([a*b for a,b in dims]);offs=np.r_[0,np.cumsum(ns)]
    q=np.array([a*a/r for a,b in dims]);p=ns/n;c=np.array([a/b for a,b in dims])
    for rep in range(10):
        H=haar(n); theta=(.0001,.02,.4,2)[rep%4];G=expm(1j*theta*(H+adj(H)))
        if rep%3==2:G=haar(n)
        F=np.array([G@e@adj(G) for e in el]);ov=np.linalg.norm(el.reshape(r,-1).conj()@F.reshape(r,-1).T,'fro')**2/r
        m=np.zeros((len(dims),len(dims)));u=m.copy();pi=m.copy()
        for i,(di,ti) in enumerate(dims):
            for j,(dj,tj) in enumerate(dims):
                V=G[offs[i]:offs[i+1],offs[j]:offs[j+1]]
                m[i,j],pi[i,j]=purity(V,di,ti,dj,tj);u[i,j]=m[i,j]/math.sqrt(ns[i]*ns[j])
        c1=np.sqrt(c[:,None]*c[None,:]); val=np.sum(m*c1*u*pi)/r;worst=max(worst,abs(ov-val))
        ck(abs(ov-val)<2e-13,'full_multiblock_reshuffle_purity')
        lost=.5*np.sum(m*(np.sqrt(c[:,None])-np.sqrt(c[None,:]))**2)/r+np.sum(m*c1*(1-u*pi))/r
        ck(abs(lost-(1-ov))<2e-13 and np.max(np.abs(m.sum(axis=0)-ns))<2e-13,'center_variance_and_stochastic_masses')
        for s in range(min(7,2**len(dims))):
            S=np.array([(s>>j)&1 for j in range(len(dims))]);lab=np.zeros(len(dims))
            for i,j in zip(*np.where(u>1/math.sqrt(2))):lab[i]=S[j]
            err=np.sum(m/n*(lab[:,None]-S[None,:])**2);cost=np.sum(m/n*(1-u))
            ck(err<cost/(1-1/math.sqrt(2))+2e-13,'partial_matching_central_classifier')
        if len(dims)==1:
            a,b=dims[0];Z=G.reshape(a,b,a,b).transpose(0,2,1,3).reshape(a*a,b*b);L,e,R=np.linalg.svd(Z,full_matrices=False)
            x=L[:,0].reshape(a,a);y=R[0].reshape(b,b)
            def polar(z):q,s,r=np.linalg.svd(z);return q@r
            U0=np.kron(polar(x),polar(y));err=np.linalg.norm(G-U0,'fro')**2/n
            ck(err<=4*(1-ov)+2e-13,'nearest_local_unitary_bound')
# Test exact purity cap for rectangular partial overlap isometries incl unequal physical codimension.
for n,d1,t1,d2,t2 in [(12,2,6,3,4),(24,3,8,4,6),(24,4,6,6,4),(17,3,5,4,4),(31,5,6,6,5),(21,4,5,5,4)]:
    z=d2/d1;J1=haar(n)[:,:d1*t1]
    for j in range(10):
        J2=haar(n)[:,:d2*t2];V=adj(J2)@J1
        H=V.reshape(d2,t2,d1,t1).transpose(0,2,1,3).reshape(d2*d1,t2*t1);lam=np.linalg.svd(H,compute_uv=False)**2;mass=lam.sum();lam/=mass
        ck(lam[0]<=d1*t2/mass+1e-13,'rectangular_reduced_eigenvalue_cap')
        A=alg([(d1,t1)]);B=alg([(d2,t2)])
        A=np.array([J1@a@adj(J1) for a in A]);B=np.array([J2@b@adj(J2) for b in B])
        ov=np.linalg.norm(B.reshape(len(B),-1).conj()@A.reshape(len(A),-1).T,'fro')**2/len(A)
        ck(abs(ov - mass**2/(d1*d1*t1*t2)*(lam@lam))<2e-13,'nested_partial_algebra_overlap')
        if d1*t1==n and d2*t2==n:ck(ov<=1-(z-1)*(2-z)/z+2e-13,'near_inclusion_integrality_obstruction')
# Two-edge Hellinger coarea, incl high-multiplicity and very thin spectral bands.
for n in (3,7,12,23,41):
 for j in range(90):
    E=rng.random(n)**3
    if j%3==0:E=np.round(5*E)/5+.01
    E/=sum(E);G=haar(n);U=abs(G)**2
    lo,hi=np.sort(rng.uniform(E.min()*.9,E.max()*1.01,2));w=hi-lo;k=np.sum((E>lo)&(E<hi))
    h=np.sum((np.sqrt(E[:,None])-np.sqrt(E[None,:]))**2*U)
    e=np.clip(E,lo,hi);I=.5*np.sum(abs(e[:,None]-e[None,:])*U)
    val=w*h/(math.sqrt(hi)-math.sqrt(lo))**2+2*math.sqrt(hi)*math.sqrt(2*k*h)
    ck(I<=val+1e-14,'thin_band_coarea_Hellinger')
    xs=np.unique(np.r_[lo,E[(E>lo)&(E<hi)],hi]);I2=0.
    for a,b in zip(xs[:-1],xs[1:]):
        p=E>(a+b)/2;I2+=(b-a)*U[p][:,~p].sum()
    ck(abs(I-I2)<1e-13,'clamped_coarea_exact')
# Disallow the tempting naive gcd argument; bounded multipliers occupy few integers.
res=0
for d,t in ((13,14),(25,26),(41,43),(83,80),(257,256),(169,187),(1681,1680),(1543,1558)):
 for K in (1,2,4,6):
    B={i*t+j*d for i in range(-K,K+1) for j in range(-K,K+1) if i*j}
    for R in (0,1,3):
        occupied=set().union(*(set(range(z-R,z+R+1)) for z in B))
        ck(len(occupied)<=4*K*K*(2*R+1),'bounded_local_index_union')
        res+=int(1 in B)
ck(res>0,'coprime_small_index_cancellation_exists')
print(json.dumps({'checks':dict(ct),'max_direct_reshuffle_error':round(worst,14),
                  'coprime_cancellation_cases':res},sort_keys=True,indent=2))
